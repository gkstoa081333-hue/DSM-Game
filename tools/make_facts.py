#!/usr/bin/env python3
"""사실표(data/facts.json) 생성. 행은 뒤에만 추가하세요(기록 키가 행 번호를 씁니다).
게임은 이 표로 문제를 양방향·부정형으로 만들고, 오답을 같은 표에서 매번 새로 뽑습니다."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
D = dict(DSM='DSM-5 체계', SCZ='조현병 스펙트럼', MOOD='기분장애', ANX='불안·강박·외상', PER='성격장애', NEU='신경인지·물질',
         TX='치료', COM='자살·지역사회·법', THY='이론·정신병리·역사', ETC='신체·해리·섭식·수면·아동', ABBR='영어 약어·용어', ENG='영단어 사전')
BOOK = {'t': '첨부 교재(정신의학 요약) · DSM-5 요약 자료', 'u': ''}

# 1) 진단 → DSM-5 범주
CAT = [
 ('조현병','조현병 스펙트럼 및 기타 정신병적 장애'),('망상장애','조현병 스펙트럼 및 기타 정신병적 장애'),('단기 정신병적 장애','조현병 스펙트럼 및 기타 정신병적 장애'),
 ('조현양상장애','조현병 스펙트럼 및 기타 정신병적 장애'),('조현정동장애','조현병 스펙트럼 및 기타 정신병적 장애'),
 ('제I형 양극성장애','양극성 및 관련 장애'),('제II형 양극성장애','양극성 및 관련 장애'),('순환성장애','양극성 및 관련 장애'),
 ('주요우울장애','우울장애'),('지속성 우울장애','우울장애'),('월경전불쾌감장애','우울장애'),('파괴적 기분조절부전장애','우울장애'),
 ('공황장애','불안장애'),('광장공포증','불안장애'),('범불안장애','불안장애'),('사회불안장애','불안장애'),('분리불안장애','불안장애'),('선택적 함구증','불안장애'),('특정공포증','불안장애'),
 ('강박장애','강박 및 관련 장애'),('신체이형장애','강박 및 관련 장애'),('저장장애','강박 및 관련 장애'),('발모광(모발뽑기장애)','강박 및 관련 장애'),('피부뜯기장애','강박 및 관련 장애'),
 ('외상후 스트레스장애','외상 및 스트레스 관련 장애'),('급성 스트레스장애','외상 및 스트레스 관련 장애'),('적응장애','외상 및 스트레스 관련 장애'),('반응성 애착장애','외상 및 스트레스 관련 장애'),('탈억제 사회관여장애','외상 및 스트레스 관련 장애'),
 ('해리성 정체감장애','해리장애'),('해리성 기억상실','해리장애'),('이인증/비현실감 장애','해리장애'),
 ('신체증상장애','신체증상 및 관련 장애'),('질병불안장애','신체증상 및 관련 장애'),('전환장애','신체증상 및 관련 장애'),('허위성장애','신체증상 및 관련 장애'),
 ('신경성 식욕부진증','급식 및 섭식장애'),('신경성 폭식증','급식 및 섭식장애'),('폭식장애','급식 및 섭식장애'),('이식증','급식 및 섭식장애'),('반추장애','급식 및 섭식장애'),
 ('유뇨증','배설장애'),('유분증','배설장애'),
 ('불면장애','수면-각성장애'),('기면증','수면-각성장애'),('과다수면장애','수면-각성장애'),('하지불안 증후군','수면-각성장애'),
 ('적대적 반항장애','파괴적, 충동조절 및 품행장애'),('간헐적 폭발장애','파괴적, 충동조절 및 품행장애'),('품행장애','파괴적, 충동조절 및 품행장애'),('방화증','파괴적, 충동조절 및 품행장애'),('도벽증','파괴적, 충동조절 및 품행장애'),
 ('도박장애','물질관련 및 중독장애'),('알코올사용장애','물질관련 및 중독장애'),
 ('섬망','신경인지장애'),('주요 신경인지장애','신경인지장애'),('경도 신경인지장애','신경인지장애'),
 ('자폐스펙트럼장애','신경발달장애'),('주의력결핍 과잉행동장애','신경발달장애'),('특정학습장애','신경발달장애'),('투렛장애','신경발달장애'),('지적장애','신경발달장애'),
 ('관음장애','변태성욕장애'),('노출장애','변태성욕장애'),('사정지연','성기능부전'),('발기장애','성기능부전'),
]
# "속하지 않는 것" 문제의 일부러 헷갈리는 정답(범주 → 그 범주로 착각하기 쉬운 다른 범주의 진단)
CAT_TRAP = {'불안장애':'강박장애','강박 및 관련 장애':'질병불안장애','외상 및 스트레스 관련 장애':'분리불안장애','우울장애':'순환성장애',
 '양극성 및 관련 장애':'파괴적 기분조절부전장애','신체증상 및 관련 장애':'신체이형장애','파괴적, 충동조절 및 품행장애':'주의력결핍 과잉행동장애',
 '신경발달장애':'적대적 반항장애','해리장애':'전환장애','급식 및 섭식장애':'유분증','조현병 스펙트럼 및 기타 정신병적 장애':'이인증/비현실감 장애','수면-각성장애':'반추장애'}

# 2) 진단 기준 기간 (영역, 진단, 기간)
DUR = [
 (D['SCZ'],'단기 정신병적 장애','1일 이상 1개월 미만'),(D['SCZ'],'조현양상장애','1개월 이상 6개월 미만'),(D['SCZ'],'조현병','6개월 이상(활성기 1개월 포함)'),
 (D['SCZ'],'망상장애','망상 1개월 이상'),(D['MOOD'],'조증 삽화','1주 이상(입원 시 기간 무관)'),(D['MOOD'],'경조증 삽화','4일 이상'),
 (D['MOOD'],'주요우울 삽화','2주 이상'),(D['MOOD'],'지속성 우울장애(성인)','2년 이상'),(D['MOOD'],'지속성 우울장애(아동·청소년)','1년 이상'),
 (D['ANX'],'범불안장애','6개월 이상'),(D['ANX'],'공황발작 이후의 걱정·회피(공황장애)','1개월 이상'),(D['ANX'],'급성 스트레스장애','외상 후 3일~1개월'),
 (D['ANX'],'외상후 스트레스장애','1개월 초과'),(D['ANX'],'적응장애의 시작','스트레스 요인 후 3개월 이내'),(D['ANX'],'분리불안장애(아동·청소년)','4주 이상'),
 (D['ETC'],'적대적 반항장애','6개월 이상'),(D['ETC'],'신경성 폭식증(주 1회 이상)','3개월 이상'),(D['ETC'],'투렛장애(첫 틱 이후)','1년 초과'),
 (D['ETC'],'불면장애(주 3회 이상)','3개월 이상'),(D['ETC'],'ADHD 증상이 처음 나타나야 하는 나이','12세 이전'),(D['MOOD'],'순환성장애(성인)','2년 이상'),
 (D['ETC'],'유뇨증 진단이 가능한 나이','5세 이상'),
]

# 3) 영어 약어 ↔ 뜻
ABBR = [
 ('SSRI','선택적 세로토닌 재흡수 억제제'),('SNRI','세로토닌·노르에피네프린 재흡수 억제제'),('TCA','삼환계 항우울제'),('MAOI','모노아민 산화효소 억제제'),
 ('NaSSA','노르아드레날린성 및 특이 세로토닌성 항우울제'),('NDRI','노르에피네프린·도파민 재흡수 억제제'),('BZD','벤조디아제핀'),
 ('ECT','전기경련요법'),('rTMS','반복 경두개 자기자극술'),('NMS','신경이완제 악성 증후군'),('EPS','추체외로 증상'),('TD','지연성 운동장애'),
 ('PTSD','외상후 스트레스장애'),('OCD','강박장애'),('OCPD','강박성 성격장애'),('GAD','범불안장애'),('MDD','주요우울장애'),('ADHD','주의력결핍 과잉행동장애'),
 ('ODD','적대적 반항장애'),('DMDD','파괴적 기분조절부전장애'),('PMDD','월경전불쾌감장애'),('BDD','신체이형장애'),('DID','해리성 정체감장애'),
 ('SUD','물질사용장애'),('AUD','알코올사용장애'),('MMSE','간이정신상태검사'),('MSE','정신상태검사'),('GAF','전반적 기능평가'),
 ('CBT','인지행동치료'),('DBT','변증법적 행동치료'),('MI','동기강화상담'),('EMDR','안구운동 민감소실 및 재처리'),('REBT','합리적 정서행동치료'),
 ('ACT(지역사회)','적극적 지역사회 치료'),('IPS','개별 배치 및 지원(지원고용)'),('HPA axis','시상하부-뇌하수체-부신 축'),('GABA','감마아미노부티르산(억제성 신경전달물질)'),
 ('PRN','필요할 때 투여'),('bid','하루 두 번'),('tid','하루 세 번'),('hs','취침 전'),('qd','하루 한 번'),
]

# 4) 약물 → 계열
DRUG = [
 ('플루옥세틴','SSRI'),('세르트랄린','SSRI'),('에스시탈로프람','SSRI'),('파록세틴','SSRI'),
 ('벤라팍신','SNRI'),('둘록세틴','SNRI'),('이미프라민','삼환계 항우울제'),('아미트립틸린','삼환계 항우울제'),('클로미프라민','삼환계 항우울제'),
 ('미르타자핀','NaSSA'),('부프로피온','NDRI'),('할로페리돌','1세대(정형) 항정신병약'),('클로르프로마진','1세대(정형) 항정신병약'),
 ('리스페리돈','2세대(비정형) 항정신병약'),('올란자핀','2세대(비정형) 항정신병약'),('쿠에티아핀','2세대(비정형) 항정신병약'),('아리피프라졸','2세대(비정형) 항정신병약'),('클로자핀','2세대(비정형) 항정신병약'),
 ('리튬','기분조절제'),('발프로산','기분조절제'),('카바마제핀','기분조절제'),('라모트리진','기분조절제'),
 ('로라제팜','벤조디아제핀'),('알프라졸람','벤조디아제핀'),('디아제팜','벤조디아제핀'),
 ('메틸페니데이트','중추신경자극제(ADHD)'),('아토목세틴','비자극제(ADHD)'),('도네페질','아세틸콜린에스테라제 억제제'),('메만틴','NMDA 수용체 길항제'),
 ('날트렉손','아편 수용체 길항제'),('디설피람','알데히드 탈수소효소 억제제'),('부프레노르핀','아편 부분 작용제'),
]
DRUG_TRAP = {'SSRI':'벤라팍신','SNRI':'플루옥세틴','삼환계 항우울제':'미르타자핀','1세대(정형) 항정신병약':'리스페리돈','2세대(비정형) 항정신병약':'할로페리돌',
 '기분조절제':'클로자핀','벤조디아제핀':'부프레노르핀'}

# 5) 약물 → 특히 주의할 부작용 (서로 겹치지 않게 고른 대표 부작용)
ADV = [
 ('클로자핀','무과립구증(정기 혈구검사)'),('리튬','갑상선기능저하증·신성 요붕증'),('발프로산','임신 중 신경관 결손'),('라모트리진','스티븐스-존슨 증후군(피부 발진)'),
 ('올란자핀','체중 증가·대사증후군'),('MAOI','티라민 음식과 고혈압 위기'),('할로페리돌','추체외로 증상'),('삼환계 항우울제','과량 복용 시 심장 독성(부정맥)'),
 ('벤조디아제핀','의존과 금단, 알코올 병용 시 호흡 억제'),('메틸페니데이트','식욕 감소·불면'),('디설피람','음주 시 홍조·구토 반응'),('트라조돈','지속발기증'),
 ('카바마제핀','저나트륨혈증'),('SSRI','성기능 장애'),
]

# 6) 학자 → 핵심 개념
PEOPLE = [
 ('Sigmund Freud','이드·자아·초자아 구조이론'),('Carl Jung','집단 무의식과 원형'),('Alfred Adler','열등감과 개인심리학'),('Erik Erikson','심리사회적 발달 8단계'),
 ('Jean Piaget','인지발달 4단계'),('John Bowlby','애착이론'),('Mary Ainsworth','낯선 상황 실험과 애착 유형'),('Margaret Mahler','분리-개별화'),
 ('Donald Winnicott','과도기 대상, 충분히 좋은 엄마'),('Heinz Kohut','자기심리학'),('Melanie Klein','편집-분열 자리와 우울 자리'),('Harry Stack Sullivan','대인관계 정신의학'),
 ('Aaron Beck','인지삼제와 인지치료'),('Albert Ellis','ABC 모형과 REBT'),('B. F. Skinner','조작적 조건형성'),('Ivan Pavlov','고전적 조건형성'),
 ('Albert Bandura','사회학습(관찰학습)'),('Martin Seligman','학습된 무기력'),('Joseph Wolpe','체계적 둔감법'),('Marsha Linehan','변증법적 행동치료(DBT)'),
 ('Miller & Rollnick','동기강화상담'),('Prochaska & DiClemente','변화단계모형'),('Emil Kraepelin','조발성 치매와 조울병 구분'),('Eugen Bleuler','조현병 명명과 4A'),
 ('Kurt Schneider','1급 증상'),('Philippe Pinel','쇠사슬을 푼 도덕치료'),('Elisabeth Kübler-Ross','죽음 수용 5단계'),('Abraham Maslow','욕구 위계'),('Carl Rogers','내담자 중심 치료'),
 ('Otto Kernberg','경계성 인격 구조'),
]

# 7) 방어기제 → 예시
DEF = [
 ('투사','자기가 화가 났으면서 "저 사람이 나한테 화났어"라고 말한다'),('전치','상사에게 혼난 뒤 집에 와서 강아지에게 화풀이한다'),
 ('반동형성','속으로 몹시 미워하는 동료에게 지나치게 친절하게 대한다'),('합리화','시험에 떨어진 뒤 "어차피 가고 싶지 않던 곳"이라고 말한다'),
 ('승화','공격적인 충동을 격투기 선수 생활로 풀어낸다'),('퇴행','동생이 태어나자 다섯 살 아이가 다시 대소변을 못 가린다'),
 ('부정','암 진단을 듣고도 "오진일 거야"라며 추가 검사를 거부한다'),('억압','어린 시절 겪은 일의 기억이 전혀 떠오르지 않는다'),
 ('억제','시험이 끝날 때까지 집안 걱정을 일부러 미뤄둔다'),('격리','끔찍한 사고를 아무 감정 없이 담담하게 이야기한다'),
 ('취소','아내에게 화를 낸 뒤 꽃을 사 와 없던 일로 하려 한다'),('동일시','존경하는 선배의 말투와 행동을 그대로 따라 한다'),
 ('주지화','이별의 슬픔을 연애 심리학 이론으로만 분석하며 이야기한다'),('신체화','불안할 때마다 두통과 복통을 호소한다'),
 ('행동화','버려질 것 같은 불안이 들면 충동적으로 폭음하거나 물건을 부순다'),('이타주의','자신의 상실 경험을 살려 같은 처지 사람들을 돕는 봉사를 한다'),
 ('분리','어제는 최고라던 치료자를 오늘은 최악이라고 비난한다'),('해리','외상 순간의 기억이 끊기고 몸 밖에서 자신을 보는 듯했다'),
]

# 8) 영어 용어 → 한국어 (그룹 안에서만 오답을 뽑음). 혜강병원 필기 대비: 영↔한 용어 쓰기 유형
ENG = [
 ('진단명','Schizophrenia','조현병'),('진단명','Schizophreniform Disorder','조현양상장애'),('진단명','Brief Psychotic Disorder','단기 정신병적 장애'),
 ('진단명','Schizoaffective Disorder','조현정동장애'),('진단명','Delusional Disorder','망상장애'),('진단명','Bipolar I Disorder','제I형 양극성장애'),
 ('진단명','Bipolar II Disorder','제II형 양극성장애'),('진단명','Cyclothymic Disorder','순환성장애'),('진단명','Major Depressive Disorder','주요우울장애'),
 ('진단명','Persistent Depressive Disorder (Dysthymia)','지속성 우울장애(기분부전증)'),('진단명','Generalized Anxiety Disorder','범불안장애'),('진단명','Panic Disorder','공황장애'),
 ('진단명','Agoraphobia','광장공포증'),('진단명','Social Anxiety Disorder','사회불안장애'),('진단명','Specific Phobia','특정공포증'),
 ('진단명','Separation Anxiety Disorder','분리불안장애'),('진단명','Selective Mutism','선택적 함구증'),('진단명','Obsessive-Compulsive Disorder','강박장애'),
 ('진단명','Hoarding Disorder','저장장애'),('진단명','Body Dysmorphic Disorder','신체이형장애'),('진단명','Trichotillomania','발모광(모발뽑기장애)'),
 ('진단명','Posttraumatic Stress Disorder','외상후 스트레스장애'),('진단명','Acute Stress Disorder','급성 스트레스장애'),('진단명','Adjustment Disorder','적응장애'),
 ('진단명','Reactive Attachment Disorder','반응성 애착장애'),('진단명','Dissociative Identity Disorder','해리성 정체감장애'),('진단명','Depersonalization/Derealization Disorder','이인증/비현실감 장애'),
 ('진단명','Somatic Symptom Disorder','신체증상장애'),('진단명','Illness Anxiety Disorder','질병불안장애'),('진단명','Conversion Disorder','전환장애'),
 ('진단명','Factitious Disorder','허위성장애'),('진단명','Anorexia Nervosa','신경성 식욕부진증'),('진단명','Bulimia Nervosa','신경성 폭식증'),
 ('진단명','Binge-Eating Disorder','폭식장애'),('진단명','Insomnia Disorder','불면장애'),('진단명','Delirium','섬망'),
 ('진단명','Major Neurocognitive Disorder','주요 신경인지장애'),('진단명','Autism Spectrum Disorder','자폐스펙트럼장애'),('진단명','Intellectual Disability','지적장애'),
 ('진단명','Conduct Disorder','품행장애'),('진단명','Oppositional Defiant Disorder','적대적 반항장애'),('진단명','Gambling Disorder','도박장애'),
 ('진단명','Alcohol Use Disorder','알코올사용장애'),('진단명','Substance Use Disorder','물질사용장애'),
 ('성격장애','Paranoid Personality Disorder','편집성 성격장애'),('성격장애','Schizoid Personality Disorder','조현성 성격장애'),('성격장애','Schizotypal Personality Disorder','조현형 성격장애'),
 ('성격장애','Antisocial Personality Disorder','반사회성 성격장애'),('성격장애','Borderline Personality Disorder','경계성 성격장애'),('성격장애','Histrionic Personality Disorder','연극성 성격장애'),
 ('성격장애','Narcissistic Personality Disorder','자기애성 성격장애'),('성격장애','Avoidant Personality Disorder','회피성 성격장애'),('성격장애','Dependent Personality Disorder','의존성 성격장애'),
 ('성격장애','Obsessive-Compulsive Personality Disorder','강박성 성격장애'),
 ('중독','Intoxication','중독(급성 중독)'),('중독','Withdrawal','금단'),('중독','Tolerance','내성'),('중독','Craving','갈망'),
 ('중독','Relapse','재발'),('중독','Abstinence','단주·단약(절제)'),('중독','Delirium Tremens','진전섬망'),('중독','Blackout','블랙아웃(일시적 기억상실)'),
 ('중독','Dual Diagnosis','이중진단'),('중독','Harm Reduction','위해감소'),('중독','Binge Drinking','폭음'),('중독','Detoxification','해독'),
 ('증상','Hallucination','환각'),('증상','Auditory Hallucination','환청'),('증상','Visual Hallucination','환시'),('증상','Delusion','망상'),
 ('증상','Persecutory Delusion','피해망상'),('증상','Grandiose Delusion','과대망상'),('증상','Ideas of Reference','관계사고'),('증상','Flat Affect','둔마된 정동'),
 ('증상','Inappropriate Affect','부적절한 정동'),('증상','Labile Affect','불안정한 정동'),('증상','Anhedonia','무쾌감증'),('증상','Avolition','무의욕증'),
 ('증상','Alogia','무언증(언어 빈곤)'),('증상','Loosening of Associations','연상의 이완'),('증상','Flight of Ideas','사고의 비약'),('증상','Pressured Speech','언어 압박'),
 ('증상','Tangentiality','사고의 이탈'),('증상','Circumstantiality','우원증'),('증상','Thought Blocking','사고 차단'),('증상','Neologism','신조어'),
 ('증상','Word Salad','말비빔'),('증상','Catatonia','긴장증'),('증상','Echolalia','반향언어'),('증상','Psychomotor Agitation','정신운동 초조'),
 ('증상','Psychomotor Retardation','정신운동 지연'),('증상','Insight','병식'),('증상','Judgment','판단력'),('증상','Orientation','지남력'),
 ('증상','Suicidal Ideation','자살사고'),('증상','Confabulation','작화증'),('증상','Obsession','강박사고'),('증상','Compulsion','강박행동'),
 ('증상','Depersonalization','이인증'),('증상','Derealization','비현실감'),
 ('임상·실천','Onset','발병'),('임상·실천','Course','경과'),('임상·실천','Prognosis','예후'),('임상·실천','Remission','관해'),
 ('임상·실천','Comorbidity','동반이환(공존질환)'),('임상·실천','Etiology','병인'),('임상·실천','Medication Adherence','복약 순응'),('임상·실천','Akathisia','좌불안석증'),
 ('임상·실천','Tardive Dyskinesia','지연성 운동장애'),('임상·실천','Extrapyramidal Symptoms','추체외로 증상'),('임상·실천','Psychoeducation','심리교육'),('임상·실천','Case Management','사례관리'),
 ('임상·실천','Psychiatric Rehabilitation','정신재활'),('임상·실천','Recovery','회복'),('임상·실천','Stigma','낙인'),('임상·실천','Involuntary Admission','비자의입원'),
 ('임상·실천','Deinstitutionalization','탈시설화'),('임상·실천','Crisis Intervention','위기개입'),('임상·실천','Self-harm','자해'),
 # --- 2026-12-11 영단어 사전 게이트용 추가(뒤에만 추가) ---
 ('진단명','Dementia','치매'),('진단명','Dissociative Amnesia','해리성 기억상실'),('진단명','Pica','이식증'),('진단명','Narcolepsy','기면증'),
 ('진단명','Tourette\'s Disorder','투렛장애'),('진단명','Attention-Deficit/Hyperactivity Disorder','주의력결핍 과잉행동장애'),('진단명','Specific Learning Disorder','특정학습장애'),
 ('진단명','Disruptive Mood Dysregulation Disorder','파괴적 기분조절부전장애'),('진단명','Premenstrual Dysphoric Disorder','월경전불쾌감장애'),('진단명','Prolonged Grief Disorder','지속적 비탄장애'),
 ('진단명','Postpartum Depression','산후우울증'),('진단명','Paraphilic Disorder','변태성욕장애'),
 ('증상','Illusion','착각'),('증상','Thought Broadcasting','사고 전파'),('증상','Thought Insertion','사고 주입'),('증상','Perseveration','보속증'),
 ('증상','Derailment','사고 탈선'),('증상','Disorientation','지남력 장애'),('증상','Dysphoria','불쾌감'),('증상','Euphoria','다행감'),
 ('증상','Paranoia','편집증(피해 의심)'),('증상','Psychosis','정신증'),('증상','Mood','기분'),('증상','Affect','정동'),('증상','Homicidal Ideation','타살사고'),
 ('방어기제','Repression','억압'),('방어기제','Suppression','억제'),('방어기제','Denial','부정'),('방어기제','Projection','투사'),
 ('방어기제','Projective Identification','투사적 동일시'),('방어기제','Displacement','전치'),('방어기제','Reaction Formation','반동형성'),('방어기제','Rationalization','합리화'),
 ('방어기제','Intellectualization','주지화'),('방어기제','Isolation of Affect','격리'),('방어기제','Undoing','취소'),('방어기제','Regression','퇴행'),
 ('방어기제','Splitting','분리'),('방어기제','Acting Out','행동화'),('방어기제','Passive Aggression','수동공격'),('방어기제','Somatization','신체화'),
 ('방어기제','Dissociation','해리'),('방어기제','Identification','동일시'),('방어기제','Introjection','내사(함입)'),('방어기제','Compensation','보상'),
 ('방어기제','Sublimation','승화'),('방어기제','Altruism','이타주의'),('방어기제','Humor','유머'),('방어기제','Anticipation','예견'),
 ('치료·약물','Antipsychotic','항정신병약물'),('치료·약물','Antidepressant','항우울제'),('치료·약물','Mood Stabilizer','기분조절제'),('치료·약물','Anxiolytic','항불안제'),
 ('치료·약물','Hypnotic','수면제'),('치료·약물','Side Effect','부작용'),('치료·약물','Agranulocytosis','무과립구증'),('치료·약물','Neuroleptic Malignant Syndrome','신경이완제 악성 증후군'),
 ('치료·약물','Acute Dystonia','급성 근긴장이상'),('치료·약물','Electroconvulsive Therapy','전기경련요법'),('치료·약물','Cognitive Behavioral Therapy','인지행동치료'),
 ('치료·약물','Dialectical Behavior Therapy','변증법적 행동치료'),('치료·약물','Motivational Interviewing','동기강화상담'),('치료·약물','Social Skills Training','사회기술훈련'),
 ('치료·약물','Psychotherapy','정신치료'),('치료·약물','Psychodrama','심리극'),('치료·약물','Placebo','위약'),('치료·약물','Systematic Desensitization','체계적 둔감법'),
 ('재활·복지','Assertive Community Treatment','적극적 지역사회 치료'),('재활·복지','Individual Placement and Support','개별 배치 및 지원'),('재활·복지','Supported Employment','지원고용'),
 ('재활·복지','Transitional Employment','과도적 고용'),('재활·복지','Housing First','주거 우선'),('재활·복지','Clubhouse','클럽하우스'),('재활·복지','Day Hospital','낮병원'),
 ('재활·복지','Peer Support Specialist','동료지원가'),('재활·복지','Strengths Perspective','강점관점'),('재활·복지','Empowerment','임파워먼트'),('재활·복지','Expressed Emotion','표현된 정서'),
 ('재활·복지','Self-Determination','자기결정'),('재활·복지','Confidentiality','비밀보장'),('재활·복지','Informed Consent','설명 후 동의'),('재활·복지','Discharge Planning','퇴원계획'),
 ('재활·복지','Revolving Door Phenomenon','회전문 현상'),('재활·복지','Therapeutic Community','치료적 공동체'),('재활·복지','Gatekeeper','게이트키퍼'),
 ('재활·복지','Psychological First Aid','심리적 응급처치'),('재활·복지','Psychological Autopsy','심리부검'),('재활·복지','Safety Planning','안전계획'),
 ('재활·복지','Protective Factor','보호요인'),('재활·복지','Risk Factor','위험요인'),('재활·복지','Least Restrictive Environment','최소 제한 환경'),('재활·복지','Self-Stigma','자기낙인'),
 ('재활·복지','Primary Prevention','1차 예방'),('재활·복지','Tertiary Prevention','3차 예방'),('재활·복지','Family Burden','가족 부담'),
 ('평가·기록','Mental Status Examination','정신상태검사'),('평가·기록','Mini-Mental State Examination','간이정신상태검사'),('평가·기록','Global Assessment of Functioning','전반적 기능평가'),
 ('평가·기록','Diagnosis','진단'),('평가·기록','Differential Diagnosis','감별진단'),('평가·기록','Chief Complaint','주호소'),('평가·기록','Present Illness','현병력'),
 ('평가·기록','Past History','과거력'),('평가·기록','Family History','가족력'),('평가·기록','Social History','사회력(사회조사)'),('평가·기록','Genogram','가계도'),
 ('평가·기록','Ecomap','생태도'),('평가·기록','Baseline','기초선'),('평가·기록','Goal Attainment Scaling','목표달성척도'),('평가·기록','Assessment','사정'),
 ('평가·기록','Intervention','개입'),('평가·기록','Termination','종결'),('평가·기록','Referral','의뢰'),
]

facts = {'version': '2026-12-08', 'src': BOOK, 'domains': D,
 'cat': CAT, 'cat_trap': CAT_TRAP, 'dur': DUR, 'abbr': ABBR, 'drug': DRUG, 'drug_trap': DRUG_TRAP, 'adv': ADV, 'people': PEOPLE, 'def': DEF, 'eng': ENG}
(root / 'data/facts.json').write_text(json.dumps(facts, ensure_ascii=False, indent=1), encoding='utf8')
print({k: len(v) for k, v in facts.items() if isinstance(v, list)})
