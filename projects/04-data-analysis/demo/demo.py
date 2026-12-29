"""Public demonstration only. All records, rules, scores and scenarios are invented.
No original data, proprietary parameters, or production code are included.
Run: python demo.py
"""
from collections import Counter, defaultdict
from pathlib import Path
import csv, json, re

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'synthetic_data'
OUT = ROOT / 'demo_output'
NOTICE = 'SYNTHETIC DEMO - NOT ORIGINAL RESEARCH RESULTS'

# Independently authored toy dictionary, not the source project's vocabulary.
CORE = ('模型训练', '损失函数', '梯度优化', '推理优化')
INTEGRATION = ('模型接口', '检索增强', '视觉质检', '语音识别')
TOOL = ('AI办公工具', '生成式工具', '人工智能')
BASE = ('编程语言', '查询语言', '容器工具')

JOBS = [
 ('J001','算法研发','研发','职责：模型训练、损失函数、梯度优化','编程语言','BUILD'),
 ('J002','系统开发','工程','职责：模型接口、检索增强、部署','编程语言|容器工具','INTEGRATE'),
 ('J003','内容运营','服务','要求：使用AI办公工具制作文案','','USE'),
 ('J004','数据专员','服务','职责：数据整理、报表','查询语言|编程语言','OTHER'),
 ('J005','视觉工程','工程','职责：视觉质检、模型接口','编程语言','INTEGRATE'),
 ('J006','研究工程','研发','职责：模型训练、推理优化','编程语言','BUILD'),
 ('J007','平面设计','服务','要求：矢量设计软件（AI缩写）、排版工具','','OTHER'),
 ('J008','行政助理','服务','公司简介：人工智能企业\n职责：文档归档','','OTHER'),
 ('J009','技术助理','工程','要求：无需模型训练；熟悉查询语言','查询语言','OTHER'),
 ('J010','产品实施','工程','职责：模型接口对接与测试','容器工具','INTEGRATE'),
 ('J011','客户运营','服务','要求：生成式工具辅助整理反馈','','USE'),
 ('J012','项目支持','服务','要求：人工智能相关知识','','USE'),
 ('J013','模型工程','研发','职责：模型训练','编程语言','REVIEW'),
 ('J014','岗位样例','服务','','','REVIEW'),
 ('J015','算法研发','研发','职责：损失函数、梯度优化','编程语言','BUILD'),
 ('J016','业务实施','工程','职责：语音识别系统配置','查询语言','INTEGRATE'),
]
# category, interest (1-5), policy response (1-5), experience (1-5), friction
SURVEY = [
 ('S001','品类A','群体甲',5,4,4,'跨区限制'),('S002','品类A','群体乙',4,5,4,'核验复杂'),
 ('S003','品类A','群体甲',4,4,3,'跨区限制'),('S004','品类A','群体乙',5,5,4,'无'),
 ('S005','品类B','群体甲',4,4,5,'核验复杂'),('S006','品类B','群体乙',3,4,4,'信息不清'),
 ('S007','品类B','群体甲',5,3,4,'核验复杂'),('S008','品类B','群体乙',4,4,4,'无'),
 ('S009','品类C','群体甲',3,2,3,'信息不清'),('S010','品类C','群体乙',2,3,4,'跨区限制'),
 ('S011','品类C','群体甲',3,3,3,'核验复杂'),('S012','品类C','群体乙',2,2,3,'无'),
]
# Invented normalized stress units; not money, prices, actual forecasts or calibrated parameters.
CHAINS = [
 ('运输','即时',0.8,0.4,0.5),('包装','传导中',0.7,0.3,0.4),
 ('纺织','传导中',0.6,0.4,0.5),('食品','待观察',0.5,0.2,0.6),
 ('工业能源','传导中',0.7,0.5,0.3),('居民能源','待观察',0.4,0.6,0.3),
]

def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w=csv.writer(f); w.writerow(["data_status", *fields]); w.writerows([["SYNTHETIC_DEMO", *row] for row in rows])

def make_data():
    write_csv(DATA/'jobs.csv',['demo_id','title','sector','description','tags','toy_expected'],JOBS)
    write_csv(DATA/'survey.csv',['demo_id','category','group','interest','response','experience','friction'],SURVEY)
    write_csv(DATA/'chains.csv',['channel','stage','shock','buffer','pass_through'],CHAINS)

def read_csv(name):
    with (DATA/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def classify(row):
    text=row['description'].strip()
    if not text: return 'REVIEW', [], 'empty description'
    # Simple public example: drop explicit company-introduction lines and negated clauses.
    text='\n'.join(s for s in text.splitlines() if not s.startswith('公司简介：'))
    text='；'.join(s for s in re.split('[；;。\n]',text) if not re.search('无需|不要求|不需要',s))
    hits={k:[w for w in vocab if w.lower() in text.lower()] for k,vocab in [('core',CORE),('integration',INTEGRATION),('tool',TOOL)]}
    evidence=[w for v in hits.values() for w in v]
    if len(hits['core'])>=2: return 'BUILD', evidence, 'multiple core signals'
    if hits['integration']: return 'INTEGRATE', evidence, 'integration signal'
    if hits['core']: return 'REVIEW', evidence, 'isolated core signal'
    if hits['tool']: return 'USE', evidence, 'tool or generic signal'
    return 'OTHER', [], 'no supported AI signal'

def explore():
    return {'notice':NOTICE,'records':{n:len(read_csv(n+'.csv')) for n in ['jobs','survey','chains']},'missing_job_description':sum(not r['description'] for r in read_csv('jobs.csv'))}

def hotspots():
    jobs=read_csv('jobs.csv'); counts=Counter(); terms=Counter(); details=[]
    for r in jobs:
        layer,evidence,reason=classify(r); counts[layer]+=1; terms.update(evidence)
        details.append([r['demo_id'],layer,'|'.join(evidence),reason])
    write_csv(OUT/'classification.csv',['demo_id','demo_layer','evidence','reason'],details)
    return {'notice':NOTICE,'layer_counts':dict(counts),'term_counts':dict(terms.most_common())}

def pain_points():
    survey=read_csv('survey.csv'); by_group=defaultdict(Counter)
    for r in survey: by_group[r['group']][r['friction']]+=1
    return {'notice':NOTICE,'friction_counts':dict(Counter(r['friction'] for r in survey if r['friction']!='无')),'group_counts':{g:dict(v) for g,v in by_group.items()},'caution':'Tiny toy sample; no statistical inference.'}

def opportunities():
    cats=defaultdict(list)
    for r in read_csv('survey.csv'):
        # Equal weights are toy design choices, not source weights.
        cats[r['category']].append(sum(int(r[k]) for k in ['interest','response','experience'])/3)
    scores={k:round(sum(v)/len(v),2) for k,v in cats.items()}
    return {'notice':NOTICE,'illustrative_priority':dict(sorted(scores.items(),key=lambda kv:-kv[1])),'caution':'Illustrative equal-weight index only; not policy ROI.'}

def scenario_scan():
    results=[]
    for r in read_csv('chains.csv'):
        # A simple illustrative formula, not a calibrated economic model.
        base=float(r['shock'])*(1-float(r['buffer']))*float(r['pass_through'])
        results.append({'channel':r['channel'],'stage':r['stage'],'baseline_demo':round(base,3),'stress_demo':round(base*1.5,3)})
    return {'notice':NOTICE,'channels':results,'caution':'Arbitrary stress units; no forecast or probabilities.'}

def self_test():
    jobs=read_csv('jobs.csv'); failures=[]
    for r in jobs:
        if classify(r)[0]!=r['toy_expected']: failures.append(r['demo_id'])
    assert not failures, failures
    assert all('notice' in f() for f in [explore,hotspots,pain_points,opportunities,scenario_scan])
    return {'notice':NOTICE,'fixture_cases_passed':len(jobs),'caution':'Hand-authored fixtures; not out-of-sample accuracy.'}

def report():
    OUT.mkdir(exist_ok=True)
    results={'notice':NOTICE,'exploration':explore(),'hotspots':hotspots(),'pain_points':pain_points(),'opportunities':opportunities(),'scenario_scan':scenario_scan(),'fixture_check':self_test()}
    (OUT/'summary.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    return results

if __name__=='__main__':
    make_data(); report(); print(NOTICE); print('Created demo_output/summary.json and classification.csv; fixture checks passed.')
