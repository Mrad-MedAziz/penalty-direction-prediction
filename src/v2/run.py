"""One offline command: python -m src.v2.run (requires saved local CSV inputs)."""
from pathlib import Path
import hashlib
import json
import os
import platform
import numpy as np
import pandas as pd
from .config import ROOT, OUT, GRID, NAMES, REVISION, SEED, DEFAULT_K, BURN_IN, EPSILON
from .sequential import prepare, run_sequence, curve, MODELS, POPULATION, ADAPTIVE
from .inference import bootstrap_difference, permutation_tests, power_analysis


def _json(path, value):
    Path(path).write_text(json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False))


def _plot(curves, robust):
    os.environ['MPLCONFIGDIR']=str(OUT/'.cache/matplotlib')
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10})
    fixed=curves[curves.model.isin(NAMES)].set_index('model').loc[NAMES]
    population_loss=float(fixed.loc['population','log_loss'])
    adaptive_loss=float(curves.set_index('model').loc['adaptive','log_loss'])
    fig,axes=plt.subplots(1,2,figsize=(11.5,4.1))
    for ax,indices in zip(axes,[np.arange(len(GRID)),np.arange(1,len(GRID))]):
        ax.plot(indices,fixed.log_loss.to_numpy()[indices],marker='o',color='#146b78',label='Fixed k')
        ax.axhline(population_loss,color='#333333',linestyle='--',label='Population (infinity)')
        ax.axhline(adaptive_loss,color='#b65327',linestyle=':',label='Past-only adaptive k')
        ax.set_xticks(indices,[str(k).rstrip('0').rstrip('.') if np.isfinite(k) else 'inf' for k in GRID[indices]])
        # The zero label must not disappear when stripping decimal zeros.
        ax.set_xticklabels(['0' if GRID[j]==0 else ('inf' if np.isinf(GRID[j]) else f'{GRID[j]:g}') for j in indices])
        ax.set_xlabel('Shrinkage strength k');ax.set_ylabel('Mean log-loss (epsilon=1e-6)')
        ax.grid(alpha=.2)
    axes[0].set_title('Full pre-specified grid')
    axes[1].set_title('Positive-k detail; k=0 remains at left')
    axes[1].legend(fontsize=8)
    fig.suptitle('Returning-taker prequential forecasts: '+str(int(curves.at[0,'attempts']))+' attempts')
    fig.tight_layout();fig.savefig(OUT/'log_loss_curve.png',dpi=180);fig.savefig(OUT/'log_loss_curve.pdf');plt.close(fig)
    fig,ax=plt.subplots(figsize=(9,4.4))
    y=np.arange(len(robust));diff=robust.adaptive_minus_population.to_numpy()
    lo=robust.lower_95.to_numpy();hi=robust.upper_95.to_numpy()
    ax.hlines(y,lo,hi,color='#146b78');ax.plot(diff,y,'o',color='#146b78')
    ax.axvline(0,color='#333333',linestyle='--');ax.set_yticks(y,[{'original':'Original','narrow':'Narrow centre','wide':'Wide centre','without_Messi_Mbappe':'Without Messi and Mbappé','Out_fourth_class':'Out as fourth class','shootout':'Shootout','non_shootout':'Non-shootout'}.get(name,name) for name in robust.scenario])
    ax.set_xlabel('Adaptive minus population log-loss (lower favours adaptive)')
    ax.set_title('Conditional player-cluster percentile intervals; not independent confirmations')
    fig.tight_layout();fig.savefig(OUT/'robustness.png',dpi=180);plt.close(fig)


def _report(summary, curves, robustness, permutations, power):
    n=summary['evaluation']['attempts'];p=summary['evaluation']['players']
    indexed=curves.set_index('model');pop=indexed.loc['population'];adapt=indexed.loc['adaptive']
    comparison=summary['comparison']['log_loss'];lo,hi=comparison['conditional_player_cluster_95_interval'];difference=comparison['adaptive_minus_population']
    if lo<=0<=hi:
        headline='The expanded sample does not resolve an adaptive-versus-population log-loss difference.'
    elif hi<0:
        headline='Adaptive shrinkage has lower log-loss than pooled history on this selected sample.'
    else:
        headline='Adaptive shrinkage has higher log-loss than pooled history on this selected sample.'
    if n<150:headline='UNDER 150 EVALUABLE ATTEMPTS: '+headline
    line=f"{n} evaluable attempts from {p} returning takers; population log-loss {pop.log_loss:.4f}, adaptive {adapt.log_loss:.4f}; adaptive minus population {difference:+.4f}, conditional player-cluster 95% interval [{lo:+.4f}, {hi:+.4f}]."
    limitations=('The primary sample excludes horizontal Out attempts and missing fields, so it is outcome-conditioned. Evaluation includes only players with an earlier available eligible penalty, and coverage is selective rather than a random population sample. Player-cluster intervals hold forecasts fixed: they neither re-run the choice of k nor rebuild the shared history, so they may understate uncertainty. Log-loss clips probabilities below 1e-6 and renormalises; raw individual and always-Left forecasts can assign zero probability to observed outcomes. The fixed-grid minimum at k=64 is descriptive, not a prospectively chosen winner. The power simulation is hypothetical, not the actual study power. V2 source event data stay local; the archived v1 CSV redistribution question remains unresolved. Pose results remain unvalidated and were not retrained.')
    top='# Penalty Direction Prediction\n\n'+headline+'\n\n'+line+'\n\n![Pre-specified log-loss versus k](reports/v2/log_loss_curve.png)\n\nOffline reproduction after the local source download:\n\n```bash\npython -m src.v2.run\n```\n\n**Limitations:** '+limitations+'\n\nSee [the pre-specified protocol](docs/protocol_v2.md), [full v2 report](reports/v2/REPORT.md), and [v2 tables](reports/v2/curve.csv).\n\n'
    (OUT/'readme_top.md').write_text(top)
    report=['# V2: pre-specified chronological shrinkage analysis','',headline,'',line,'','## Design and provenance','',
            'The primary object is the fixed score-versus-k curve. Adaptive k uses only earlier available returning-taker losses; k=4 is fixed until 20 such evaluations are available. Ties prefer four, then closest finite k, then smaller k. No other same-day match contributes history, tuning losses or burn-in count. Predictions precede the current outcome.','',
            'Source revision: `'+REVISION+'`. Protocol commits are recorded separately in the Git history, before v2 model scoring. The source window and all grids remain those specified in docs/protocol_v2.md.','',
            '## Sample and exclusions','','```json\n'+json.dumps(summary['source'],indent=2)+'\n```','',
            'Players/attempts meeting available-prior thresholds:\n','| Minimum prior attempts | Players | Evaluated attempts |','| --- | --- | --- |']
    for row in summary['prior_thresholds']:report.append(f"| {row['minimum_prior']} | {row['players']} | {row['attempts']} |")
    report+=['','## Fixed family and references','',curves.to_markdown(index=False,floatfmt='.5f'),'','![Curve](log_loss_curve.png)','',
             'The raw k=0 estimator is the individual empirical frequency and infinity is the smoothed available pool. Brier score and accuracy use raw forecasts. Log-loss clips below 1e-6 and renormalises for every method. Zero-realised-probability counts expose forecasts affected by that numerical convention. The majority direction reference is always Left; the other fixed reference is uniform.','',
             'Adaptive selection frequencies (not a single hindsight winner):','','```json\n'+json.dumps(summary['adaptive_k_counts'],indent=2)+'\n```','',
             '## Conditional uncertainty','','```json\n'+json.dumps(summary['comparison'],indent=2)+'\n```','',limitations,'',
             '## Pre-specified robustness','',robustness.to_markdown(index=False,floatfmt='.5f'),'','![Robustness](robustness.png)','',
             'Narrow/wide/four-class scenarios recompute labels and histories. Without-star excludes Messi and Mbappé from history as well as scoring. Shootout splits score the primary forecast stream rather than tuning after seeing each subgroup. Samples differ; these are not independent confirmations.','',
             'Observed robustness conclusions: '+ '; '.join(row.scenario+(': lower adaptive log-loss' if row.upper_95<0 else (': higher adaptive log-loss' if row.lower_95>0 else ': interval includes zero')) for row in robustness.itertuples()) + '. These conditional intervals do not establish general superiority.', '', '## Permutation diagnostics and serial dependence','','```json\n'+json.dumps(permutations,indent=2)+'\n```','',
             'The within-player ordering/performance diagnostic preserves player marginals and holds the observed pooled forecast path fixed. It cannot test whether all stable individual preferences exist. The serial test also preserves player marginals. The between-player test shuffles labels within calendar years; opponent and competition differences remain uncontrolled. These are pre-specified secondary diagnostics; raw and Holm-adjusted p-values are shown. Cramer V is a finite-sample descriptive association measure; its bootstrap interval is not the permutation null distribution. Failure to reject does not establish strategic randomisation.','',
             '## Hypothetical power, not the actual study power','',
             'Assumed population (L,C,R)=(.50,.20,.30), half of players shifted by +delta in Left and half by -delta; residual mass is allocated in 2:3 C:R ratio. The test uses the exact marginal Left counts, so simulation of unused C/R assignments is unnecessary. The null threshold is calibrated separately for every design. These assumptions are not estimated football facts. The exercise detects propensity heterogeneity, not a five-point accuracy gain or a particular log-loss improvement.','',
             '| Left propensity effect | Attempts per player | Smallest tested players reaching 80% | Total penalties | Estimated power | Monte Carlo SE |','| --- | --- | --- | --- | --- | --- |']
    for delta in [.05,.10,.20]:
        for m in [2,5,10,20]:
            eligible=power[(power.left_propensity_effect==delta)&(power.attempts_per_player==m)&(power.estimated_power>=.8)].sort_values('players')
            if eligible.empty:report.append(f'| {delta:g} | {m} | Not reached on grid | - | - | - |')
            else:
                row=eligible.iloc[0];report.append(f'| {delta:g} | {m} | {int(row.players)} | {int(row.total_penalties)} | {row.estimated_power:.4f} | {row.monte_carlo_se:.4f} |')
    small=power[(power.left_propensity_effect==.05)&(power.estimated_power>=.8)]
    if small.empty:
        power_note='The 5-percentage-point propensity-heterogeneity scenario did not reach 80% estimated power anywhere on the tested grid.'
    else:
        required=int(small.total_penalties.min());have=summary['source']['eligible_attempts']
        power_note=f'The smallest tested design reaching 80% estimated power for delta=.05 uses {required} penalties; this dataset has {have} eligible attempts. '
        power_note+=('The available total falls short of that scenario threshold. ' if have<required else 'The available total exceeds that scenario count, which does not guarantee comparable power. ')
        power_note+='Unequal real player histories, source selection and temporal variation prevent treating that scenario as the actual study power.'
    report+=['',power_note,'','Full simulation grid: power.csv. Values near 80% have Monte Carlo uncertainty; no interpolation or universal required sample size is claimed.','',
             '## Reproduction, rights and open items','',
             'One network-free command from the saved local input CSVs: `python -m src.v2.run`. A new checkout first installs src/v2/requirements.txt and runs `python -m src.v2.data` against the pinned official source. Inputs, event inventories, raw caches and per-attempt forecasts are deliberately not redistributed. Only aggregate v2 analysis is committed; the archived v1 source-record packaging is a separate unresolved issue described in the cleanup audit.','',
             'Permission for redistribution of the already committed v1 source records and source-agreement registration/compliance have not been verified. The file-by-file audit in ../cleanup_audit.md lists the options; no other event provider was included without a completed licence/convention audit.','',
             'The author formulated the research questions, wrote the original v1 code and performed the manual annotations. AI tools (ChatGPT/Codex) were used to implement the v2 pipeline and tests, optimise code, run verification and automation, and edit the text. Automatic pose landmarks come from the published source. This is a personal study comprising the v1 pilot and the v2 shrinkage analysis, without a claim of an established biomechanical result, a newly trained neural network or operational goalkeeper performance.','', 'Optional online-learning/regret baselines were not planned or run. They would require a separately committed protocol amendment. Pose work is archived and unvalidated; no new pose model was trained.','']
    (OUT/'REPORT.md').write_text('\n'.join(report))
    short='## V2: pre-specified shrinkage analysis\n\n'+headline+' '+line+'\n\n'+limitations+'\n\nSee the [full v2 report](v2/REPORT.md), [score curve](v2/curve.csv) and [protocol](../docs/protocol_v2.md) for cohort/exclusion counts, robustness, the pre-specified permutation diagnostics and hypothetical power scenarios.\n\n'
    (OUT/'report_section.md').write_text(short)


def main():
    path=OUT/'inputs/penalties.csv'
    if not path.exists():raise SystemExit('Local source CSV missing. First run python -m src.v2.data under the source terms; no network is used by this analysis command.')
    OUT.mkdir(parents=True,exist_ok=True);(OUT/'predictions').mkdir(exist_ok=True)
    source=pd.read_csv(path)
    frame=prepare(source);result=run_sequence(frame);curves=curve(result)
    curves.to_csv(OUT/'curve.csv',index=False)
    comparison=bootstrap_difference(frame,result)
    mask=result['evaluable'];evaluation={'attempts':int(mask.sum()),'players':int(frame.loc[mask,'player_id'].nunique())}
    print('Primary evaluations:',evaluation,flush=True)
    print(curves.to_string(index=False),flush=True)
    records=frame.copy();records['prior_penalties']=result['prior'];records['available_validation_attempts']=result['available_validation'];records['evaluable']=mask
    records['selected_k']=[NAMES[i] for i in result['chosen']]
    for j,name in enumerate(MODELS):
        for metric in ('log_loss','brier','accuracy'):records[metric+'_'+name]=result[metric][:,j]
    records.to_csv(OUT/'predictions/primary.csv',index=False)
    np.savez_compressed(OUT/'predictions/primary_probabilities.npz',raw=result['raw'],target=result['target'],evaluable=mask)
    robust=[]
    cases=[('original',frame,result,None)]
    for name,kwargs in [('narrow',{'left':39.30,'right':40.70}),('wide',{'left':38.60,'right':41.40}),('without_Messi_Mbappe',{'exclude_stars':True}),('Out_fourth_class',{'fourth':True})]:
        f=prepare(source,**kwargs);r=run_sequence(f);cases.append((name,f,r,None))
        curve(r).to_csv(OUT/f'curve_{name}.csv',index=False)
    cases.extend([('shootout',frame,result,frame.period.eq(5).to_numpy()),('non_shootout',frame,result,frame.period.ne(5).to_numpy())])
    for number,(name,f,r,subset) in enumerate(cases):
        values=bootstrap_difference(f,r,subset,SEED+number)
        valid=r['evaluable'] if subset is None else r['evaluable'] & subset
        row=values['log_loss'];ci=row['conditional_player_cluster_95_interval']
        robust.append({'scenario':name,'attempts':values['attempts'],'players':values['players'],
                       'population_log_loss':float(r['log_loss'][valid,POPULATION].mean()),'adaptive_log_loss':float(r['log_loss'][valid,ADAPTIVE].mean()),
                       'adaptive_minus_population':row['adaptive_minus_population'],'lower_95':ci[0],'upper_95':ci[1]})
    robustness=pd.DataFrame(robust);robustness.to_csv(OUT/'robustness.csv',index=False)
    for name,subset in [('shootout',frame.period.eq(5).to_numpy()),('non_shootout',frame.period.ne(5).to_numpy())]:curve(result,subset).to_csv(OUT/f'curve_{name}.csv',index=False)
    print('Computing pre-specified permutation diagnostics...',flush=True)
    permutations=permutation_tests(frame,result);_json(OUT/'permutation_tests.json',permutations)
    print('Computing hypothetical power design grid...',flush=True)
    power=power_analysis();power.to_csv(OUT/'power.csv',index=False)
    matches=pd.read_csv(OUT/'inputs/matches.csv')
    inventory=matches.groupby(['competition_id','competition_name','season_id','season_name'],dropna=False).agg(matches=('match_id','size'),penalties=('penalties','sum')).reset_index()
    inventory.to_csv(OUT/'competition_seasons.csv',index=False)
    if (OUT/'inputs/source_metadata.json').exists():
        _json(OUT/'source_summary.json',json.loads((OUT/'inputs/source_metadata.json').read_text()))
    source_summary=json.loads((OUT/'source_summary.json').read_text())
    source_counts={'matches':len(matches),'matches_with_penalty':int(matches.penalties.gt(0).sum()),'extracted_penalties':len(source),
                   'observed_match_dates':[str(matches.match_date.min()),str(matches.match_date.max())],
                   'observed_penalty_dates':[str(source.match_date.min()),str(source.match_date.max())],
                   'eligible_attempts':len(frame),'eligible_players':int(frame.player_id.nunique()),
                   'competitions_with_penalties':int(source.competition_id.nunique()),'seasons_with_matches':len(inventory),
                   'exclusions':source.exclusion_reason.value_counts().to_dict(),'revision':REVISION}
    thresholds=[{'minimum_prior':t,'players':int(frame.loc[result['prior']>=t,'player_id'].nunique()),'attempts':int((result['prior']>=t).sum())} for t in [1,3,5]]
    chosen=pd.Series([NAMES[i] for i in result['chosen'][mask]]).value_counts().to_dict()
    summary={'design':{'k_grid':[('infinity' if np.isinf(k) else float(k)) for k in GRID], 'default_k':DEFAULT_K, 'burn_in_available_evaluations':BURN_IN, 'log_loss_epsilon':EPSILON, 'tie_rule':'prefer four, otherwise closest finite k, then smaller k', 'population_additive_smoothing':.5}, 'source':source_counts,'evaluation':evaluation,'prior_thresholds':thresholds,'adaptive_k_counts':chosen,
             'comparison':comparison,'under_150_warning':evaluation['attempts']<150,
             'input_csv_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
             'environment':{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__},
             'limitations':['outcome-conditioned eligibility','selective men-only source coverage','shared population-history dependence not removed by conditional player bootstrap','numerical clipping','within-player ordering test is not a test of all stable individual habits'],
             'optional_online_learning':'not planned or run'}
    _json(OUT/'summary.json',summary)
    _plot(curves,robustness);_report(summary,curves,robustness,permutations,power)
    print('Offline v2 tables, figures and report complete:',OUT,flush=True)


if __name__=='__main__':main()
