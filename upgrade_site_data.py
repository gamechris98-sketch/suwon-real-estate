# -*- coding: utf-8 -*-
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1. Load monthly_comparison.json
with open(os.path.join(BASE_DIR, 'monthly_comparison.json'), 'r', encoding='utf-8') as f:
    monthly_comp = json.load(f)

# 2. Read real_estate_data.js
js_path = os.path.join(BASE_DIR, 'real_estate_data.js')
with open(js_path, 'r', encoding='utf-8') as f:
    js_content = f.read()

# Parse INJECTED_ANALYSIS_DATA
match = re.search(r'const INJECTED_ANALYSIS_DATA = ({.*?});\n', js_content)
if not match:
    raise RuntimeError("Could not find INJECTED_ANALYSIS_DATA in real_estate_data.js")

analysis_data = json.loads(match.group(1))

# Update asking price bands and add pioneer_zone / asking_eval metadata
updates = {
    'yeongtong_edupark': {
        'naver_asking': 110000,
        'ask_low': 98000,
        'ask_mid': 110000,
        'ask_high': 120000,
        'asking_gap': 110000 - analysis_data['yeongtong_edupark']['curr'],
        'asking_gap_pct': round((110000 - analysis_data['yeongtong_edupark']['curr']) / analysis_data['yeongtong_edupark']['curr'] * 100, 1),
        'gap_price': 110000 - analysis_data['yeongtong_edupark']['jeonse'],
        'target_bid': 103000,
        'bargain_status': 'normal',
        'pioneer_badge': '🔥 선도지구 1순위 (영통3단지 통합 3,500세대+)',
        'pioneer_color': 'bg-rose-50 text-rose-600 border-rose-200',
        'asking_eval': '⚠️ 11.5~12억 호가 과열 (비례적정 10.5~11.0억)',
        'asking_eval_color': 'text-amber-600'
    },
    'yeongtong_geukdong': {
        'naver_asking': 95000,
        'ask_low': 88000,
        'ask_mid': 95000,
        'ask_high': 102000,
        'asking_gap': 95000 - analysis_data['yeongtong_geukdong']['curr'],
        'asking_gap_pct': round((95000 - analysis_data['yeongtong_geukdong']['curr']) / analysis_data['yeongtong_geukdong']['curr'] * 100, 1),
        'gap_price': 95000 - analysis_data['yeongtong_geukdong']['jeonse'],
        'target_bid': 89500,
        'bargain_status': 'good',
        'pioneer_badge': '🏗️ 신나무실5단지 통합재건축 추진 (초역세권)',
        'pioneer_color': 'bg-indigo-50 text-indigo-600 border-indigo-200',
        'asking_eval': '✅ 적정 키맞추기 (에듀파크 대비 -1.5억 갭)',
        'asking_eval_color': 'text-emerald-600'
    },
    'yeongtong_punglim': {
        'naver_asking': 95000,
        'ask_low': 89000,
        'ask_mid': 95000,
        'ask_high': 105000,
        'asking_gap': 95000 - analysis_data['yeongtong_punglim']['curr'],
        'asking_gap_pct': round((95000 - analysis_data['yeongtong_punglim']['curr']) / analysis_data['yeongtong_punglim']['curr'] * 100, 1),
        'gap_price': 95000 - analysis_data['yeongtong_punglim']['jeonse'],
        'target_bid': 88500,
        'bargain_status': 'good',
        'pioneer_badge': '🏗️ 신나무실5단지 통합재건축 추진 (학원가인접)',
        'pioneer_color': 'bg-indigo-50 text-indigo-600 border-indigo-200',
        'asking_eval': '✅ 적정 키맞추기 (9억 초반 매물 가성비 우수)',
        'asking_eval_color': 'text-emerald-600'
    },
    'yeongtong_shinmyung': {
        'naver_asking': 87000,
        'ask_low': 82000,
        'ask_mid': 87000,
        'ask_high': 95000,
        'asking_gap': 87000 - analysis_data['yeongtong_shinmyung']['curr'],
        'asking_gap_pct': round((87000 - analysis_data['yeongtong_shinmyung']['curr']) / analysis_data['yeongtong_shinmyung']['curr'] * 100, 1),
        'gap_price': 87000 - analysis_data['yeongtong_shinmyung']['jeonse'],
        'target_bid': 83500,
        'bargain_status': 'urgent',
        'pioneer_badge': '🛡️ 신나무실6단지 통합재건축 검토 (안전마진)',
        'pioneer_color': 'bg-emerald-50 text-emerald-700 border-emerald-200',
        'asking_eval': '💎 저평가 안전마진 (실거래 8.85~9.0억 하방지지)',
        'asking_eval_color': 'text-blue-600'
    },
    'yeongtong_dongbo': {
        'naver_asking': 86000,
        'ask_low': 79000,
        'ask_mid': 86000,
        'ask_high': 92000,
        'asking_gap': 86000 - analysis_data['yeongtong_dongbo']['curr'],
        'asking_gap_pct': round((86000 - analysis_data['yeongtong_dongbo']['curr']) / analysis_data['yeongtong_dongbo']['curr'] * 100, 1),
        'gap_price': 86000 - analysis_data['yeongtong_dongbo']['jeonse'],
        'target_bid': 81000,
        'bargain_status': 'good',
        'pioneer_badge': '🛡️ 신나무실6단지 통합재건축 검토 (가성비 1위)',
        'pioneer_color': 'bg-emerald-50 text-emerald-700 border-emerald-200',
        'asking_eval': '💎 저평가 안전마진 (에듀파크 대비 -2.5억 갭)',
        'asking_eval_color': 'text-blue-600'
    },
    'mangpo_hillstate': {
        'pioneer_badge': '👑 망포 랜드마크 준신축 (인동선·트램 수혜)',
        'pioneer_color': 'bg-violet-50 text-violet-700 border-violet-200',
        'asking_eval': '⚖️ 고점 호가 버티기 (추격매수 주의 / 급매 선별)',
        'asking_eval_color': 'text-amber-600'
    },
    'mangpo_ipark': {
        'pioneer_badge': '🏢 망포 대단지 브랜드 타운 (1,783세대)',
        'pioneer_color': 'bg-violet-50 text-violet-700 border-violet-200',
        'asking_eval': '⚖️ 실거래 14.05억 안착 (호가 14.5억 보합)',
        'asking_eval_color': 'text-slate-600'
    },
    'mangpo_skview': {
        'pioneer_badge': '🚇 망포역 도보권 준신축',
        'pioneer_color': 'bg-blue-50 text-blue-600 border-blue-200',
        'asking_eval': '💡 실거래(11.7억) 대비 호가(11.2억) 메리트',
        'asking_eval_color': 'text-emerald-600'
    },
    'mangpo_sujain': {
        'pioneer_badge': '🏫 망포 학군 밀집 준신축',
        'pioneer_color': 'bg-slate-100 text-slate-600 border-slate-200',
        'asking_eval': '⚠️ 실거래 대비 호가 괴리(+16.9%) 네고 필수',
        'asking_eval_color': 'text-amber-600'
    },
    'maetan_weve': {
        'pioneer_badge': '🏭 삼성전자 직주근접 3,391세대 대단지',
        'pioneer_color': 'bg-amber-50 text-amber-700 border-amber-200',
        'asking_eval': '✅ 전고점(8.75억) 회복 시도 구간',
        'asking_eval_color': 'text-emerald-600'
    },
    'maegyo_skview': {
        'pioneer_badge': '🌟 매교 신축 대장 3,603세대 초역세권',
        'pioneer_color': 'bg-emerald-50 text-emerald-700 border-emerald-200',
        'asking_eval': '🔥 신고가(11.9억) 돌파 후 호가 소화 중',
        'asking_eval_color': 'text-rose-600'
    },
    'maegyo_hillstate': {
        'pioneer_badge': '🌟 매교역·수원역(GTX-C) 더블 생활권 신축',
        'pioneer_color': 'bg-emerald-50 text-emerald-700 border-emerald-200',
        'asking_eval': '💡 실거래(10.5억) 대비 급매 호가(9.8억) 매력',
        'asking_eval_color': 'text-emerald-600'
    }
}

for aid, u in updates.items():
    if aid in analysis_data:
        analysis_data[aid].update(u)

# Build INJECTED_PIONEER_GWONSEON object
pioneer_gwonseon_data = {
    'updated_at': '2026-10-30',
    'monthly_comparison': monthly_comp[-18:], # Recent 18 months (2025.05 ~ 2026.10)
    'gwonseon_leaders': [
        {"name": "수원하늘채더퍼스트1단지", "dong": "곡반정동", "built": "2021년", "trades_2026": 71, "avg_2026": 79549, "latest_price": 93000, "max_2026": 98900, "max_date": "2026.10.21", "asking": 95000, "jeonse": 52000, "jeonse_ratio": 65.4, "gap": 27500, "rebound_24_26": "+23.3%", "note": "권선구 국평 최고가 1위 (9.89억 돌파, 10억 눈앞)"},
        {"name": "호반써밋수원", "dong": "금곡동", "built": "2017년", "trades_2026": 22, "avg_2026": 85205, "latest_price": 97500, "max_2026": 97500, "max_date": "2026.10.14", "asking": 95000, "jeonse": 54000, "jeonse_ratio": 65.8, "gap": 28000, "rebound_24_26": "+25.0%", "note": "신분당선 호매실역 초역세권 대장 (권선구 최고가 2위)"},
        {"name": "호반베르디움더센트럴", "dong": "금곡동", "built": "2017년", "trades_2026": 40, "avg_2026": 81815, "latest_price": 86000, "max_2026": 93500, "max_date": "2026.07.17", "asking": 89000, "jeonse": 54000, "jeonse_ratio": 66.0, "gap": 27800, "rebound_24_26": "+21.4%", "note": "호매실 중심상권·역세권 핵심 대단지"},
        {"name": "수원하늘채더퍼스트2단지", "dong": "곡반정동", "built": "2021년", "trades_2026": 53, "avg_2026": 74039, "latest_price": 83000, "max_2026": 93000, "max_date": "2026.09.19", "asking": 85000, "jeonse": 50000, "jeonse_ratio": 67.5, "gap": 24000, "rebound_24_26": "+20.8%", "note": "영통·망포 인접 신축 대단지 낙수효과 집중"},
        {"name": "수원아이파크시티4단지", "dong": "권선동", "built": "2015년", "trades_2026": 44, "avg_2026": 64593, "latest_price": 75700, "max_2026": 78000, "max_date": "2026.09.07", "asking": 76000, "jeonse": 45000, "jeonse_ratio": 69.7, "gap": 19500, "rebound_24_26": "+20.0%", "note": "7,000세대 단일 브랜드 시티 (7단지 최고 8.6억)"},
        {"name": "호매실역서희스타힐스", "dong": "금곡동", "built": "2019년", "trades_2026": 77, "avg_2026": 60466, "latest_price": 68200, "max_2026": 68200, "max_date": "2026.10.05", "asking": 68000, "jeonse": 43000, "jeonse_ratio": 71.1, "gap": 17400, "rebound_24_26": "+18.6%", "note": "2026년 권선구 국평 최다 거래 단지 (77건, 갭투자 1.7억)"}
    ],
    'pioneer_zones': [
        {
            "zone": "청명마을 (영통 3단지 통합)",
            "complexes": "에듀파크(1,242) + 대우(492) + 동신(492)",
            "scale": "2,226세대 ➔ 약 3,500세대+ 랜드마크",
            "status": "🔥 선도지구 1순위 유력 (전용 포털·동의율 선두)",
            "target_far": "최대 350% 목표",
            "pros": "청명역 초역세권 · 영덕중 학군 · 영흥숲공원 인접",
            "price_impact": "에듀파크 실거래 10.05억 찍은 후 호가 11.0~12.0억 분출 중 (선도지구 기대감 선반영)",
            "risk": "11.5~12억 호가는 권선 대장 상승률(+23%) 대비 +47~60% 과열. 선도지구 탈락 또는 추가분담금(3~5억) 확정 시 조정 주의"
        },
        {
            "zone": "살구골마을 (살구골 7단지 통합)",
            "complexes": "진덕 + 서광 + 성지 + 동아 + 현대",
            "scale": "약 1,800여 세대 통합 재건축",
            "status": "⚡ 신탁방식(한국토지신탁 등) 도입 속도전",
            "target_far": "330% ~ 350% 목표",
            "pros": "영통역 중심상업지구 · 대형 학원가 도보권",
            "price_impact": "신탁사 사업설명회 개최 및 동의서 징구 가속화로 매물 회수 움직임",
            "risk": "복수 단지 간 대지지분 및 상가 권리관계 조율 핵심"
        },
        {
            "zone": "신나무실마을 (5단지 / 6단지 블록 통합)",
            "complexes": "극동·풍림(5단지) / 동보·신명(6단지)",
            "scale": "블록별 1,200~1,600세대급 통합 추진",
            "status": "🔄 기존 리모델링에서 통합재건축·선도지구 노선 선회",
            "target_far": "330% ~ 350% 목표",
            "pros": "영통역(수인분당선+인동선 환승) 도보 역세권 + 학군 공유",
            "price_impact": "극동(9.2억)·풍림(8.97억) 호가 9.5~10.5억, 동보(8.35억)·신명(9.0억) 호가 8.5~9.5억으로 에듀파크 대비 1.5~2.5억 안전마진 확보",
            "risk": "에듀파크가 11억 실거래 체결 시 극동·풍림은 즉시 10억 클럽 동반 안착 유력"
        },
        {
            "zone": "벽적골 · 황골마을 권역",
            "complexes": "벽적골 주공·롯데·두산 / 황골 주공·쌍용 등",
            "scale": "블록별 1,500~2,500세대급 대단지 연대",
            "status": "📋 기본계획 고시 맞춘 통합 연대 및 동의율 수렴",
            "target_far": "320% ~ 350% 목표",
            "pros": "소형·중소형 비중 높아 소액 갭투자 및 진입장벽 가장 낮음",
            "price_impact": "영통 중심부 신고가 랠리의 후발 갭메우기 수요 유입",
            "risk": "기존 용적률 및 세대당 평균 대지지분 확인 필수"
        }
    ],
    'chain_reaction_11b': [
        {"step": "1단계 (발단)", "title": "영통 에듀파크 84㎡ 실거래 11.0억 공식 등재", "desc": "10.05억(9월) 일시적 돌파 의구심을 깨고 10억이 확고한 바닥(지지선)으로 전환, 매도자 호가는 12.0~12.5억으로 재상향"},
        {"step": "2단계 (영통 1차 전이)", "title": "신나무실 극동·풍림 '10억 클럽' 강제 편입", "desc": "에듀파크와의 역사적 갭(-8,000만~1억) 유지를 위해 현재 9.5~9.8억 매물이 즉시 소진되며 실거래 9.8~10.2억 돌파"},
        {"step": "3단계 (영통 2차 전이)", "title": "신나무실 동보·신명 '9억 초중반' 키맞추기 완성", "desc": "10억대 진입 부담을 느낀 학군 실수요자가 6단지로 유입되며 동보·신명 실거래가 8.3~9.0억 ➔ 9.2~9.5억으로 레벨업"},
        {"step": "4단계 (권선구 파급)", "title": "권선 대장(곡반정 하늘채 9.89억) 10억 공식 돌파", "desc": "'영통 30년 구축도 11억인데 5년 차 대단지 신축이 10억 미만일 수 없다'는 앵커링 효과로 권선 대장주 10.2~10.5억 안착"}
    ]
}

# Replace INJECTED_ANALYSIS_DATA in js_content
new_analysis_str = "const INJECTED_ANALYSIS_DATA = " + json.dumps(analysis_data, ensure_ascii=False) + ";\n"
js_content = js_content[:match.start()] + new_analysis_str + js_content[match.end():]

# Add or replace INJECTED_PIONEER_GWONSEON before // ======== AUTO_UPDATE_ZONE_END ========
pioneer_js_line = "const INJECTED_PIONEER_GWONSEON = " + json.dumps(pioneer_gwonseon_data, ensure_ascii=False) + ";\n"
if "const INJECTED_PIONEER_GWONSEON =" in js_content:
    js_content = re.sub(r'const INJECTED_PIONEER_GWONSEON = .*?;\n', pioneer_js_line, js_content)
else:
    js_content = js_content.replace("// ======== AUTO_UPDATE_ZONE_END ========", pioneer_js_line + "// ======== AUTO_UPDATE_ZONE_END ========")

with open(js_path, 'w', encoding='utf-8') as f:
    f.write(js_content)

print("Updated real_estate_data.js successfully!")
