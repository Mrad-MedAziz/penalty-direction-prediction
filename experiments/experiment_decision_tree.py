"""Compare one fixed shallow tree specification on existing cue groups/folds."""
from pathlib import Path
import json
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text

from experiments.experiment_body_cues import GROUPS, ALL

ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data/processed/body_cue_comparison'
OUT=ROOT/'data/processed/decision_tree'
PARAMETERS={'max_depth':2,'min_samples_leaf':5,'random_state':42}


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    features=pd.read_csv(SOURCE/'primary_features.csv').set_index('kick_id',drop=False)
    folds=pd.read_csv(SOURCE/'primary_folds.csv')
    old=pd.read_csv(SOURCE/'predictions_delay_3.csv').set_index('kick_id')
    assert features.index.is_unique and len(features)==33
    assert set(features.index)==set(old.index)==set(folds.test_kick_id)
    predictions=features[['kick_id','frame','actual_source_label']].copy()
    summary=[]
    for group,columns in {**GROUPS,'combined':ALL}.items():
        predicted={}
        for _,fold in folds.iterrows():
            test=int(fold.test_kick_id)
            train=json.loads(fold.training_kick_ids)
            assert test not in train and set(train)==set(features.index)-{test}
            model=DecisionTreeClassifier(**PARAMETERS)
            model.fit(features.loc[train,columns],features.loc[train,'actual_source_label'])
            assert model.get_depth()<=2
            leaves=model.tree_.children_left==-1
            assert (model.tree_.n_node_samples[leaves]>=5).all()
            predicted[test]=model.predict(features.loc[[test],columns])[0]
        predictions[group+'_prediction']=pd.Series(predicted)
        correct=predictions[group+'_prediction']==predictions.actual_source_label
        predictions[group+'_correct']=correct
        summary.append({'family':'decision_tree','cue_group':group,'correct':int(correct.sum()),
                        'total':len(predictions),'accuracy_percent':float(correct.mean()*100)})
        # Illustrative full-sample rules only, never used for held-out scoring.
        illustrative=DecisionTreeClassifier(**PARAMETERS).fit(features[columns],features.actual_source_label)
        (OUT/f'{group}_training_rules_NOT_VALIDATED.txt').write_text(
            'ILLUSTRATIVE FULL-SAMPLE FIT. These are not the 33 held-out models,\n'
            'nor independent physical rules. Do not score this tree on training rows.\n\n'
            +export_text(illustrative,feature_names=columns),encoding='utf-8')
        logistic_name='combined_additive' if group=='combined' else group
        old_correct=old.loc[features.index,logistic_name+'_prediction']==features.actual_source_label
        summary.append({'family':'logistic_regression','cue_group':group,'correct':int(old_correct.sum()),
                        'total':len(features),'accuracy_percent':float(old_correct.mean()*100)})
    majority=old.loc[features.index,'majority_prediction']==features.actual_source_label
    summary.append({'family':'majority','cue_group':'none','correct':int(majority.sum()),
                    'total':len(features),'accuracy_percent':float(majority.mean()*100)})
    predictions.to_csv(OUT/'predictions.csv',index=False)
    results=pd.DataFrame(summary)
    results.to_csv(OUT/'summary.csv',index=False)
    (OUT/'metadata.json').write_text(json.dumps({'parameters':PARAMETERS,'sample_size':len(features),
       'fold_source':'body_cue_comparison/primary_folds.csv','tuned':False,
       'validation':'identical leave-one-kick-out folds, not player-disjoint',
       'source_timing_and_viewpoint_limitations':'unchanged from body-cue experiment'},indent=2))
    print(results.round(2).to_string(index=False))


if __name__=='__main__':main()
