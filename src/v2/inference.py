"""Pre-specified conditional cluster intervals, permutations and design simulation."""
import numpy as np
import pandas as pd
from .config import SEED, BOOTSTRAPS, PERMUTATIONS, POWER_DRAWS
from .sequential import run_sequence, POPULATION, ADAPTIVE


def bootstrap_difference(frame, result, mask=None, seed=SEED):
    mask=result['evaluable'] if mask is None else result['evaluable'] & np.asarray(mask)
    group=frame.player_code.to_numpy()[mask]
    unique,codes=np.unique(group,return_inverse=True)
    rng=np.random.default_rng(seed)
    sizes=np.bincount(codes,minlength=len(unique))
    draws=rng.integers(0,len(unique),size=(BOOTSTRAPS,len(unique)))
    denominator=sizes[draws].sum(axis=1)
    out={}
    for metric in ('log_loss','brier','accuracy'):
        difference=result[metric][mask,ADAPTIVE]-result[metric][mask,POPULATION]
        sums=np.bincount(codes,weights=difference,minlength=len(unique))
        values=sums[draws].sum(axis=1)/denominator
        out[metric]={'adaptive_minus_population':float(difference.mean()),
                     'conditional_player_cluster_95_interval':np.quantile(values,[.025,.975]).tolist()}
    out['players']=len(unique);out['attempts']=int(mask.sum())
    return out


def pearson(table):
    table=np.asarray(table,dtype=float)
    table=table[table.sum(axis=1)>0][:,table.sum(axis=0)>0]
    n=table.sum()
    if n==0 or min(table.shape)<=1:return 0.,0.
    expected=np.outer(table.sum(axis=1),table.sum(axis=0))/n
    stat=float(((table-expected)**2/expected).sum())
    return stat,float(np.sqrt(stat/(n*min(table.shape[0]-1,table.shape[1]-1))))


def _transition_counts(players, target, previous, pcount, classes):
    valid=previous>=0
    key=players[valid]*classes*classes+target[previous[valid]]*classes+target[valid]
    return np.bincount(key,minlength=pcount*classes*classes).reshape(pcount,classes,classes)


def _cluster_v(table_by_player, seed, transition=False):
    rng=np.random.default_rng(seed);p=len(table_by_player);values=[]
    for _ in range(BOOTSTRAPS):
        sampled=table_by_player[rng.integers(0,p,size=p)]
        values.append(pearson(sampled.sum(axis=0) if transition else sampled)[1])
    return np.quantile(values,[.025,.975]).tolist()


def permutation_tests(frame, result):
    target=frame.target.to_numpy(dtype=int);players=frame.player_code.to_numpy(dtype=int)
    pcount=int(players.max())+1;classes=3
    groups=[np.flatnonzero(players==p) for p in range(pcount)]
    previous=result['previous'];mask=result['evaluable']
    observed_improvement=float((result['log_loss'][mask,POPULATION]-result['log_loss'][mask,ADAPTIVE]).mean())
    transitions=_transition_counts(players,target,previous,pcount,classes)
    serial_stat,serial_v=pearson(transitions.sum(axis=0))
    present=transitions.sum(axis=(1,2))>0
    # Between-player test includes players with >=2 eligible attempts, including first attempts.
    appearances=np.bincount(players,minlength=pcount)
    keep=np.flatnonzero(appearances>=2)
    hetero_mask=np.isin(players,keep);hp=players[hetero_mask];hy=target[hetero_mask]
    table=np.bincount(hp*classes+hy,minlength=pcount*classes).reshape(pcount,classes)[keep]
    hetero_stat,hetero_v=pearson(table)
    years=frame.match_date.str.slice(0,4).to_numpy()[hetero_mask]
    year_groups=[np.flatnonzero(years==year) for year in np.unique(years)]
    rng=np.random.default_rng(SEED+100)
    exceed=np.zeros(3,dtype=int)
    for b in range(PERMUTATIONS):
        perm=target.copy()
        for indices in groups:perm[indices]=rng.permutation(target[indices])
        trial=run_sequence(frame,targets=perm,fixed_population=result['raw'][:,POPULATION])
        improvement=float((trial['log_loss'][mask,POPULATION]-trial['log_loss'][mask,ADAPTIVE]).mean())
        transition_stat=pearson(_transition_counts(players,perm,previous,pcount,classes).sum(axis=0))[0]
        hetero=hy.copy()
        for indices in year_groups:hetero[indices]=rng.permutation(hy[indices])
        htable=np.bincount(hp*classes+hetero,minlength=pcount*classes).reshape(pcount,classes)[keep]
        exceed += np.array([improvement>=observed_improvement-1e-12,
                            transition_stat>=serial_stat-1e-12,
                            pearson(htable)[0]>=hetero_stat-1e-12])
        if (b+1)%100==0:print(f'Permutation diagnostics: {b+1}/{PERMUTATIONS}',flush=True)
    pvalues=(1+exceed)/(PERMUTATIONS+1)
    order=np.argsort(pvalues);adjusted=np.empty(3);running=0.
    for rank,index in enumerate(order):
        running=max(running,float(pvalues[index])*(3-rank));adjusted[index]=min(1.,running)
    serial_interval=_cluster_v(transitions[present],SEED+200,True)
    hetero_interval=_cluster_v(table,SEED+201,False)
    out={}
    for i,name in enumerate(['within_player_ordering_performance','serial_dependence','between_player_heterogeneity']):
        out[name]={'permutation_p':float(pvalues[i]),'holm_adjusted_p':float(adjusted[i]),'permutations':PERMUTATIONS}
    out['within_player_ordering_performance'].update({'population_minus_adaptive_log_loss':observed_improvement,
       'interpretation':'Conditional ordering diagnostic; preserves player marginals and holds observed population forecasts fixed. Not a test for all stable individual preferences.'})
    out['serial_dependence'].update({'pearson_statistic':serial_stat,'cramers_v':serial_v,'conditional_cluster_95_interval':serial_interval,
                                    'transitions':int(transitions.sum()),'transition_table':transitions.sum(axis=0).tolist(),
                                    'interpretation':'Within-player exchangeability null; non-rejection does not establish deliberate randomisation.'})
    out['between_player_heterogeneity'].update({'pearson_statistic':hetero_stat,'cramers_v':hetero_v,'conditional_cluster_95_interval':hetero_interval,
                                              'players':len(keep),'attempts':int(hetero_mask.sum()),
                                              'interpretation':'Year-blocked permutation; source/competition/opponent confounding remains.'})
    return out


def power_analysis():
    rng=np.random.default_rng(SEED+300);rows=[]
    for players in [20,50,100,200,500]:
        for attempts in [2,5,10,20]:
            null=rng.binomial(attempts,.5,size=(POWER_DRAWS,players))
            variance=attempts*.5*.5
            null_stat=((null-attempts*.5)**2/variance).sum(axis=1)
            critical=float(np.quantile(null_stat,.95));null_rate=float((null_stat>critical).mean())
            for delta in [.05,.10,.20]:
                probabilities=np.r_[np.repeat(.5+delta,players//2),np.repeat(.5-delta,players//2)]
                sample=rng.binomial(attempts,probabilities,size=(POWER_DRAWS,players))
                statistic=((sample-attempts*.5)**2/variance).sum(axis=1)
                power=float((statistic>critical).mean())
                rows.append({'players':players,'attempts_per_player':attempts,'total_penalties':players*attempts,'left_propensity_effect':delta,
                             'estimated_power':power,'monte_carlo_se':float(np.sqrt(power*(1-power)/POWER_DRAWS)),
                             'null_rejection_rate':null_rate,'null_critical_value':critical,'null_simulations':POWER_DRAWS,'alternative_simulations':POWER_DRAWS})
    return pd.DataFrame(rows)
