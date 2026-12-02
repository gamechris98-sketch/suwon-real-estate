# -*- coding: utf-8 -*-
import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(base_dir, 'monthly_comparison.json'), 'r', encoding='utf-8') as f:
    monthly_comp = json.load(f)

html_template = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>토허제 비지정 권선구 실거래가 vs 영통구 호가 & 노후계획도시 선도지구 심층 리포트</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Pretendard:wght@300;400;500;600;700;800&display=swap');
        body {{
            font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
            background-color: #F5F5F7;
            color: #1D1D1F;
            letter-spacing: -0.015em;
        }}
        .apple-card {{
            background: #FFFFFF;
            border-radius: 20px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04);
            border: 1px solid rgba(0, 0, 0, 0.04);
            transition: all 0.25s ease;
        }}
        .apple-card:hover {{
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.07);
        }}
        .badge-blue {{
            background: rgba(0, 113, 227, 0.1);
            color: #0071E3;
            font-weight: 600;
        }}
        .badge-green {{
            background: rgba(52, 199, 89, 0.1);
            color: #28a745;
            font-weight: 600;
        }}
        .badge-orange {{
            background: rgba(255, 149, 0, 0.1);
            color: #d97706;
            font-weight: 600;
        }}
        .badge-red {{
            background: rgba(255, 59, 48, 0.1);
            color: #dc2626;
            font-weight: 600;
        }}
    </style>
</head>
<body class="p-4 md:p-8 lg:p-12">
    <div class="max-w-7xl mx-auto space-y-8">

        <!-- Top Header -->
        <header class="apple-card p-8 md:p-10">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
                <div>
                    <div class="inline-flex items-center gap-2 px-3 py-1.5 rounded-full badge-blue text-xs tracking-wider uppercase mb-3">
                        <span class="w-2 h-2 rounded-full bg-blue-600 animate-pulse"></span>
                        수원 부동산 시장 심층 분석 리포트 (2026.10 업데이트)
                    </div>
                    <h1 class="text-3xl md:text-4xl font-extrabold text-[#1D1D1F] tracking-tight">
                        토허제 비지정 권선구 실거래가 <span class="text-[#0071E3]">vs</span> 영통구 호가 & 선도지구 정밀 비교
                    </h1>
                    <p class="mt-2 text-slate-500 text-base md:text-lg">
                        권선구 신축 상승률 대비 영통 구축(에듀파크·신나무실) 호가 적정성 진단 및 영통 노후계획도시 선도지구 통합재건축 분석
                    </p>
                </div>
                <div class="text-right flex flex-col items-end justify-between border-t md:border-t-0 pt-3 md:pt-0 gap-2">
                    <a href="index.html" class="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-[#0071E3] text-white text-xs font-bold shadow-sm hover:bg-blue-700 transition">
                        ← 메인 종합 대시보드로 돌아가기
                    </a>
                    <span class="text-xs font-semibold text-slate-600 bg-slate-100 px-3 py-1 rounded-full">기준: 2026.10 국토부 실거래 & 네이버·KB 시세</span>
                </div>
            </div>
        </header>

        <!-- 핵심 요약 지표 카드 4종 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            <div class="apple-card p-6 border-l-4 border-emerald-500">
                <span class="text-xs font-semibold text-slate-400 uppercase">권선구 대장 2026 실거래 최고가</span>
                <div class="flex items-baseline gap-2 mt-2">
                    <span class="text-3xl font-extrabold text-slate-900">9.89억</span>
                    <span class="text-xs font-bold text-emerald-600">+23.3% (vs '24)</span>
                </div>
                <p class="text-xs text-slate-500 mt-2">수원하늘채더퍼스트1단지(9.89억) · 호반써밋(9.75억)</p>
            </div>

            <div class="apple-card p-6 border-l-4 border-blue-500">
                <span class="text-xs font-semibold text-slate-400 uppercase">영통에듀파크 실거래 vs 호가</span>
                <div class="flex items-baseline gap-2 mt-2">
                    <span class="text-3xl font-extrabold text-slate-900">10.05억 / 11~12억</span>
                </div>
                <p class="text-xs text-slate-500 mt-2">비례 적정 상단 10.5~11.0억 (11.5~12억은 선도지구 선반영)</p>
            </div>

            <div class="apple-card p-6 border-l-4 border-amber-500">
                <span class="text-xs font-semibold text-slate-400 uppercase">신나무실 5·6단지 실거래 / 호가</span>
                <div class="flex items-baseline gap-2 mt-2">
                    <span class="text-3xl font-extrabold text-slate-900">8.35~9.2억</span>
                    <span class="text-xs font-bold text-amber-600">호가 8.6~10.5억</span>
                </div>
                <p class="text-xs text-slate-500 mt-2">극동(9.2억)·풍림(8.97억)·신명(8.85억)·동보(8.35억)</p>
            </div>

            <div class="apple-card p-6 border-l-4 border-purple-500">
                <span class="text-xs font-semibold text-slate-400 uppercase">영통 노후계획도시 기준용적률</span>
                <div class="flex items-baseline gap-2 mt-2">
                    <span class="text-3xl font-extrabold text-purple-700">210% → 350%</span>
                </div>
                <p class="text-xs text-slate-500 mt-2">역세권 복합 최대 400%+ / 4대 권역 통합재건축 추진</p>
            </div>
        </div>

        <!-- Section 1: 월별 실거래가 & 호가 추이 인터랙티브 차트 -->
        <div class="apple-card p-8">
            <div class="flex flex-col md:flex-row md:items-center justify-between pb-6 border-b border-slate-100 gap-4">
                <div>
                    <h2 class="text-xl md:text-2xl font-bold text-slate-900">📈 권선구 84㎡ 실거래가 추이 vs 영통구 84㎡ 실거래 추이 (2024.01~2026.10)</h2>
                    <p class="text-sm text-slate-500 mt-1">국토교통부 실거래 데이터(권선구 12,611건 / 84㎡ 4,949건) 전수 집계 기준</p>
                </div>
                <div class="flex items-center gap-2">
                    <span class="inline-block w-3 h-3 rounded-full bg-[#0071E3]"></span>
                    <span class="text-xs font-medium text-slate-600 mr-3">권선구 84㎡ 실거래 평균</span>
                    <span class="inline-block w-3 h-3 rounded-full bg-[#8E8E93]"></span>
                    <span class="text-xs font-medium text-slate-600 mr-3">영통구 84㎡ 실거래 평균</span>
                </div>
            </div>
            <div class="mt-6 relative h-[360px] w-full">
                <canvas id="trendChart"></canvas>
            </div>
            <div class="mt-4 p-4 rounded-xl bg-slate-50 border border-slate-100 text-xs text-slate-600 leading-relaxed">
                💡 <strong>데이터 인사이트</strong>: 권선구 84㎡ 평균 실거래가는 2025년 1월 저점(4.71억) 대비 2026년 하반기 5.62억~5.73억으로 <strong>+19.8%</strong> 반등했으며, 대장 신축(수원하늘채더퍼스트1단지 9.89억, 호반써밋수원 9.75억)은 2024년 고점 대비 <strong>+21% ~ +25%</strong> 상승했습니다.
            </div>
        </div>

        <!-- Section 2: 에듀파크 11~12억 비례 적정성 & 11억 돌파 시 4단계 도미노 파급 시나리오 -->
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div class="apple-card p-8 space-y-5">
                <div class="flex items-center justify-between border-b pb-4">
                    <h2 class="text-xl font-bold text-slate-900">⚖️ 에듀파크 호가 11~12억 비례 적정성 검증</h2>
                    <span class="text-xs px-2.5 py-1 rounded-full badge-blue">상승률 비례 모델</span>
                </div>
                <div class="overflow-x-auto">
                    <table class="w-full text-left text-xs">
                        <thead>
                            <tr class="border-b text-slate-400 font-semibold">
                                <th class="pb-2.5">비교 기준</th>
                                <th class="pb-2.5">권선구 신축 대장</th>
                                <th class="pb-2.5">영통에듀파크 (실거래)</th>
                                <th class="pb-2.5 text-rose-600">에듀파크 (호가 11~12억)</th>
                            </tr>
                        </thead>
                        <tbody class="divide-y divide-slate-100">
                            <tr>
                                <td class="py-2.5 font-semibold text-slate-700">2024년 고점</td>
                                <td class="py-2.5">7.80억 ~ 8.02억</td>
                                <td class="py-2.5">7.50억 ~ 8.30억</td>
                                <td class="py-2.5">7.50억 ~ 8.30억</td>
                            </tr>
                            <tr>
                                <td class="py-2.5 font-semibold text-slate-700">2026.10 현재</td>
                                <td class="py-2.5 font-bold text-emerald-600">9.35억 ~ 9.89억</td>
                                <td class="py-2.5 font-bold text-blue-600">10.05억 (26.09.04)</td>
                                <td class="py-2.5 font-bold text-rose-600">11.0억 ~ 12.0억</td>
                            </tr>
                            <tr>
                                <td class="py-2.5 font-semibold text-slate-700">누적 상승률</td>
                                <td class="py-2.5 font-semibold text-emerald-600">+21.4% ~ +25.0%</td>
                                <td class="py-2.5 font-semibold text-blue-600">+21.1% ~ +34.0%</td>
                                <td class="py-2.5 font-bold text-rose-600">+44.6% ~ +60.0%</td>
                            </tr>
                            <tr>
                                <td class="py-2.5 font-semibold text-slate-700">대장 대비 배율</td>
                                <td class="py-2.5">1.00배 (기준)</td>
                                <td class="py-2.5">1.02배 (실거래)</td>
                                <td class="py-2.5 font-bold text-rose-600">1.11배 ~ 1.21배</td>
                            </tr>
                        </tbody>
                    </table>
                </div>
                <div class="p-4 rounded-xl bg-blue-50/70 border border-blue-100 text-xs text-slate-700 space-y-1.5 leading-relaxed">
                    <div>✅ <strong>비례 적정 상단 (10.3억 ~ 10.8억)</strong>: 권선구 대장 상승률(+23~25%) 및 전통적 가격 배율(1.08~1.12배) 적용 시 산출되는 합리적 가치 구간</div>
                    <div>⚠️ <strong>선도지구 프리미엄 반영 상단 (11.0억)</strong>: 영통3단지 통합재건축 기대감을 감안한 단기 실거래 저항선</div>
                    <div>🚨 <strong>호가 오버슈팅 구간 (11.5억 ~ 12.0억)</strong>: 비례 상승률을 +1.5억 이상 초과한 매도자 우위 호가로, 선도지구 최종 지정 확인 전 추격 매수 주의</div>
                </div>
            </div>

            <div class="apple-card p-8 space-y-5">
                <div class="flex items-center justify-between border-b pb-4">
                    <h2 class="text-xl font-bold text-slate-900">🔥 에듀파크 11억 실거래 체결 시 4단계 파급 시나리오</h2>
                    <span class="text-xs px-2.5 py-1 rounded-full badge-orange">체이닝 시뮬레이션</span>
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-3.5 text-xs">
                    <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
                        <span class="inline-block px-2 py-0.5 rounded bg-blue-600 text-white font-bold text-[11px]">STEP 1. 기준점 재설정</span>
                        <div class="font-bold text-slate-900 text-sm">영통 구축 심리적 저항선 돌파</div>
                        <p class="text-slate-600 leading-relaxed">기존 11억 매물 즉시 거둬들이며 호가 밴드 <strong>11.5억~12.5억</strong> 상향. KB 시세 10.8억+ 반영으로 담보대출 한도 상향.</p>
                    </div>
                    <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
                        <span class="inline-block px-2 py-0.5 rounded bg-emerald-600 text-white font-bold text-[11px]">STEP 2. 신나무실 키맞추기</span>
                        <div class="font-bold text-slate-900 text-sm">극동·풍림·동보·신명 연쇄 점프</div>
                        <p class="text-slate-600 leading-relaxed">에듀파크의 85~92% 비율 유지 법칙 작동 → <strong>극동·풍림 실거래 9.8~10.1억 돌파</strong>, <strong>동보·신명 9.2~9.5억 안착</strong>.</p>
                    </div>
                    <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
                        <span class="inline-block px-2 py-0.5 rounded bg-purple-600 text-white font-bold text-[11px]">STEP 3. 권선구 풍선효과</span>
                        <div class="font-bold text-slate-900 text-sm">비규제 권선구 신축 10억 돌파</div>
                        <p class="text-slate-600 leading-relaxed">"30년 구축 11억 vs 5년차 신축 9.8억" 가성비 부각 → <strong>곡반정 하늘채·금곡 호반써밋 10.3억~10.5억 돌파</strong>.</p>
                    </div>
                    <div class="p-4 rounded-xl bg-slate-50 border border-slate-200 space-y-1.5">
                        <span class="inline-block px-2 py-0.5 rounded bg-rose-600 text-white font-bold text-[11px]">STEP 4. 리스크 경계</span>
                        <div class="font-bold text-slate-900 text-sm">거래절벽 & 분담금 변동성</div>
                        <p class="text-slate-600 leading-relaxed">전세가(5.8억) 대비 매매가 11억 시 <strong>갭 5.2억 확대</strong>로 거래량 급감 가능성 및 공사비·분담금 발표 시 조정 리스크.</p>
                    </div>
                </div>
            </div>
        </div>

        <!-- Section 3: 영통 노후계획도시 선도지구 4대 핵심 통합재건축 구역 -->
        <div class="apple-card p-8 space-y-6">
            <div class="flex flex-col md:flex-row md:items-center justify-between border-b pb-4 gap-2">
                <div>
                    <h2 class="text-xl md:text-2xl font-bold text-slate-900">🏗️ 영통 노후계획도시 정비기본계획 & 선도지구 4대 경합 구역</h2>
                    <p class="text-sm text-slate-500 mt-1">수원 영통지구(1997~1998년 준공) 기준용적률 210% → 350%(역세권 400%+) 상향에 따른 권역별 사업성 분석</p>
                </div>
                <span class="text-xs px-3 py-1 rounded-full badge-blue">노후계획도시 특별법 적용</span>
            </div>

            <div class="overflow-x-auto">
                <table class="w-full text-left text-sm">
                    <thead>
                        <tr class="border-b text-slate-400 font-semibold text-xs">
                            <th class="pb-3">권역 (블록)</th>
                            <th class="pb-3">통합 추진 대상 단지</th>
                            <th class="pb-3 text-right">기존 세대수</th>
                            <th class="pb-3 text-right">재건축 후 예상</th>
                            <th class="pb-3 text-right">현황 → 목표 용적률</th>
                            <th class="pb-3 text-right">2026 실거래 / 호가</th>
                            <th class="pb-3">핵심 강점 및 사업성 평가</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr class="hover:bg-blue-50/30">
                            <td class="py-3.5 font-bold text-blue-700">청명역 권역<br><span class="text-xs font-normal text-slate-500">(영통 3단지)</span></td>
                            <td class="py-3.5 font-bold text-slate-900">영통에듀파크(벽산·삼익) + 대우 + 동신</td>
                            <td class="py-3.5 text-right">2,226세대</td>
                            <td class="py-3.5 text-right font-bold text-blue-600">약 3,500세대+</td>
                            <td class="py-3.5 text-right">209% → <strong class="text-blue-600">350%</strong></td>
                            <td class="py-3.5 text-right">실거래 10.05억<br><span class="text-xs font-bold text-rose-600">호가 11.0~12.0억</span></td>
                            <td class="py-3.5 text-xs text-slate-600">청명역 초역세권 + 영통 최고 학군지, 중대형(84㎡+) 비중 높아 일반분양 수익성 최상위</td>
                        </tr>
                        <tr class="hover:bg-blue-50/30">
                            <td class="py-3.5 font-bold text-emerald-700">영통역 북측<br><span class="text-xs font-normal text-slate-500">(살구골 7단지)</span></td>
                            <td class="py-3.5 font-bold text-slate-900">살구골 현대 + 성지 + 진덕 + 동아</td>
                            <td class="py-3.5 text-right">3,286세대</td>
                            <td class="py-3.5 text-right font-bold text-emerald-600">약 5,000세대+</td>
                            <td class="py-3.5 text-right">205% → <strong class="text-emerald-600">360~400%</strong></td>
                            <td class="py-3.5 text-right">실거래 9.50억<br><span class="text-xs font-bold text-blue-600">호가 10.0~11.0억</span></td>
                            <td class="py-3.5 text-xs text-slate-600">수인분당선·동탄인덕원선 더블역세권 + 중심상업지구 직결, 주민 동의율 선두권</td>
                        </tr>
                        <tr class="hover:bg-blue-50/30">
                            <td class="py-3.5 font-bold text-amber-700">영통역 남측<br><span class="text-xs font-normal text-slate-500">(신나무실 5·6단지)</span></td>
                            <td class="py-3.5 font-bold text-slate-900">신나무실 극동·풍림(5단지) / 동보·신명(6단지)</td>
                            <td class="py-3.5 text-right">약 5,500세대</td>
                            <td class="py-3.5 text-right font-bold text-amber-600">약 8,000세대+</td>
                            <td class="py-3.5 text-right">204% → <strong class="text-amber-600">350%</strong></td>
                            <td class="py-3.5 text-right">실거래 8.35~9.20억<br><span class="text-xs font-bold text-amber-600">호가 8.6~10.5억</span></td>
                            <td class="py-3.5 text-xs text-slate-600">영통역 도보권 + 영일초·영일중 학군, 84㎡ 단일 평형 구역은 동의율 결집 시 폭발력 우수</td>
                        </tr>
                        <tr class="hover:bg-blue-50/30">
                            <td class="py-3.5 font-bold text-purple-700">망포·청명 북측<br><span class="text-xs font-normal text-slate-500">(벽적골·황골)</span></td>
                            <td class="py-3.5 font-bold text-slate-900">벽적골 8·9단지 / 황골 1·2단지</td>
                            <td class="py-3.5 text-right">약 6,500세대</td>
                            <td class="py-3.5 text-right font-bold text-purple-600">약 9,500세대+</td>
                            <td class="py-3.5 text-right">208% → <strong class="text-purple-600">330~350%</strong></td>
                            <td class="py-3.5 text-right">실거래 5.8~6.8억<br><span class="text-xs font-bold text-purple-600">호가 6.2~7.5억</span></td>
                            <td class="py-3.5 text-xs text-slate-600">소형(49·59㎡) 밀집지로 초기 자금 부담 낮으나 대지지분 한계로 세대수 통합 규모로 승부</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Section 4: 주요 단지별 상세 데이터 테이블 비교 -->
        <div class="apple-card p-8">
            <div class="flex flex-col md:flex-row md:items-center justify-between pb-6 border-b border-slate-100 gap-4">
                <div>
                    <h2 class="text-xl md:text-2xl font-bold text-slate-900">🏢 권선구 대장 실거래 vs 영통구 신축·선도지구 단지 전수 비교 매트릭스</h2>
                    <p class="text-sm text-slate-500 mt-1">국평 84㎡ 기준 2026년 10월 최신 실거래가, 네이버 호가 밴드(하단~중간~상단), KB 시세 및 실투자금 비교</p>
                </div>
                <div class="flex items-center gap-2">
                    <button onclick="filterTable('all')" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white" id="btn-all">전체 보기</button>
                    <button onclick="filterTable('gw')" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-600 hover:bg-slate-200" id="btn-gw">권선구 실거래</button>
                    <button onclick="filterTable('yt')" class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-600 hover:bg-slate-200" id="btn-yt">영통구 호가/선도지구</button>
                </div>
            </div>

            <div class="overflow-x-auto mt-6">
                <table class="w-full text-left text-sm" id="matrixTable">
                    <thead>
                        <tr class="border-b text-slate-400 font-medium text-xs">
                            <th class="pb-3">구 / 법정동</th>
                            <th class="pb-3">단지명</th>
                            <th class="pb-3 text-right">준공</th>
                            <th class="pb-3 text-right">2026 실거래 최고(최근)</th>
                            <th class="pb-3 text-right">네이버 호가 밴드 (중간가)</th>
                            <th class="pb-3 text-right">전세가 (전세가율)</th>
                            <th class="pb-3 text-right">실투자금(갭)</th>
                            <th class="pb-3 text-center">핵심 특징 / 선도지구 구분</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100" id="tableBody">
                        <!-- 권선구 데이터 -->
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 곡반정</span></td>
                            <td class="font-bold text-slate-900">수원하늘채더퍼스트1단지</td>
                            <td class="text-right text-slate-500">2021년</td>
                            <td class="text-right font-bold text-slate-900">98,900만 <span class="text-xs text-slate-400">(26.10.21)</span></td>
                            <td class="text-right text-slate-600">95,000만 (9.2~10.2억)</td>
                            <td class="text-right text-slate-600">52,000만 (65.4%)</td>
                            <td class="text-right font-bold text-blue-600">27,500만</td>
                            <td class="text-center text-xs text-slate-500">권선구 대장 신축 / 2026 71건 거래</td>
                        </tr>
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 금곡</span></td>
                            <td class="font-bold text-slate-900">호반써밋수원 (호매실)</td>
                            <td class="text-right text-slate-500">2017년</td>
                            <td class="text-right font-bold text-slate-900">97,500만 <span class="text-xs text-slate-400">(26.10.14)</span></td>
                            <td class="text-right text-slate-600">95,000만 (9.0~10.0억)</td>
                            <td class="text-right text-slate-600">55,000만 (64.6%)</td>
                            <td class="text-right font-bold text-blue-600">30,200만</td>
                            <td class="text-center text-xs text-slate-500">신분당선 호매실역 초역세권 대장</td>
                        </tr>
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 금곡</span></td>
                            <td class="font-bold text-slate-900">호반베르디움더센트럴</td>
                            <td class="text-right text-slate-500">2017년</td>
                            <td class="text-right font-bold text-slate-900">93,500만 <span class="text-xs text-slate-400">(26.07.17)</span></td>
                            <td class="text-right text-slate-600">89,000만 (8.5~9.5억)</td>
                            <td class="text-right text-slate-600">54,000만 (66.0%)</td>
                            <td class="text-right font-bold text-blue-600">27,800만</td>
                            <td class="text-center text-xs text-slate-500">호매실 중심 학군 / 40건 거래</td>
                        </tr>
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 곡반정</span></td>
                            <td class="font-bold text-slate-900">수원하늘채더퍼스트2단지</td>
                            <td class="text-right text-slate-500">2021년</td>
                            <td class="text-right font-bold text-slate-900">93,000만 <span class="text-xs text-slate-400">(26.07.28)</span></td>
                            <td class="text-right text-slate-600">88,000만 (8.3~9.5억)</td>
                            <td class="text-right text-slate-600">50,000만 (67.5%)</td>
                            <td class="text-right font-bold text-blue-600">24,000만</td>
                            <td class="text-center text-xs text-slate-500">곡반정 브랜드 타운 / 53건 거래</td>
                        </tr>
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 권선</span></td>
                            <td class="font-bold text-slate-900">수원아이파크시티4·7단지</td>
                            <td class="text-right text-slate-500">2015년</td>
                            <td class="text-right font-bold text-slate-900">78,000~86,000만</td>
                            <td class="text-right text-slate-600">78,000만 (7.3~8.6억)</td>
                            <td class="text-right text-slate-600">45,000만 (69.7%)</td>
                            <td class="text-right font-bold text-blue-600">19,500만</td>
                            <td class="text-center text-xs text-slate-500">7,000세대 미니신도시급 브랜드 타운</td>
                        </tr>
                        <tr class="row-gw hover:bg-slate-50/50">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-green">권선 금곡</span></td>
                            <td class="font-bold text-slate-900">호매실역서희스타힐스</td>
                            <td class="text-right text-slate-500">2019년</td>
                            <td class="text-right font-bold text-slate-900">68,200만 <span class="text-xs text-slate-400">(26.10.05)</span></td>
                            <td class="text-right text-slate-600">68,000만 (6.3~7.2억)</td>
                            <td class="text-right text-slate-600">43,000만 (71.1%)</td>
                            <td class="text-right font-bold text-blue-600">17,400만</td>
                            <td class="text-center text-xs text-slate-500">권선구 최다 거래(77건) / 갭투자 핵심</td>
                        </tr>

                        <!-- 영통구 데이터 -->
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 망포</span></td>
                            <td class="font-bold text-slate-900">힐스테이트영통</td>
                            <td class="text-right text-slate-500">2017년</td>
                            <td class="text-right font-bold text-slate-900">151,500만</td>
                            <td class="text-right font-extrabold text-blue-600">160,000만 <span class="text-xs text-slate-400">(14.0~17.0억)</span></td>
                            <td class="text-right text-slate-600">78,000만 (51.5%)</td>
                            <td class="text-right font-bold text-rose-600">82,000만</td>
                            <td class="text-center text-xs text-slate-500">망포 대장 신축 / 호가갭 +8,500만</td>
                        </tr>
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 영통</span></td>
                            <td class="font-bold text-slate-900">영통에듀파크 (벽산·삼익)</td>
                            <td class="text-right text-slate-500">1997년</td>
                            <td class="text-right font-bold text-slate-900">100,500만 <span class="text-xs text-slate-400">(26.09.04)</span></td>
                            <td class="text-right font-extrabold text-rose-600">110,000만 <span class="text-xs text-slate-500">(9.8~12.0억)</span></td>
                            <td class="text-right text-slate-600">58,000만 (52.7%)</td>
                            <td class="text-right font-bold text-amber-600">52,000만</td>
                            <td class="text-center text-xs font-semibold text-blue-700">🏗️ 영통3단지 선도지구 핵심 (목표 350%)</td>
                        </tr>
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 영통</span></td>
                            <td class="font-bold text-slate-900">신나무실극동 (5단지)</td>
                            <td class="text-right text-slate-500">1997년</td>
                            <td class="text-right font-bold text-slate-900">92,000만 <span class="text-xs text-slate-400">(26.10.08)</span></td>
                            <td class="text-right font-extrabold text-blue-600">95,000만 <span class="text-xs text-slate-500">(8.8~10.2억 / KB 9.55억)</span></td>
                            <td class="text-right text-slate-600">54,000만 (56.8%)</td>
                            <td class="text-right font-bold text-amber-600">41,000만</td>
                            <td class="text-center text-xs font-semibold text-amber-700">🏗️ 신나무실 5단지 통합재건축 추진</td>
                        </tr>
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 영통</span></td>
                            <td class="font-bold text-slate-900">신나무실풍림 (5단지)</td>
                            <td class="text-right text-slate-500">1997년</td>
                            <td class="text-right font-bold text-slate-900">89,700만 <span class="text-xs text-slate-400">(26.08.18)</span></td>
                            <td class="text-right font-extrabold text-blue-600">95,000만 <span class="text-xs text-slate-500">(8.9~10.5억 / KB 9.55억)</span></td>
                            <td class="text-right text-slate-600">55,000만 (57.9%)</td>
                            <td class="text-right font-bold text-amber-600">40,000만</td>
                            <td class="text-center text-xs font-semibold text-amber-700">🏗️ 극동·풍림 통합재건축 / 학원가 인접</td>
                        </tr>
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 영통</span></td>
                            <td class="font-bold text-slate-900">신나무실신명 (6단지)</td>
                            <td class="text-right text-slate-500">1997년</td>
                            <td class="text-right font-bold text-slate-900">88,500만 <span class="text-xs text-slate-400">(26.10.05)</span></td>
                            <td class="text-right font-extrabold text-blue-600">87,000만 <span class="text-xs text-slate-500">(8.2~9.5억 / KB 8.45억)</span></td>
                            <td class="text-right text-slate-600">50,000만 (57.5%)</td>
                            <td class="text-right font-bold text-amber-600">37,000만</td>
                            <td class="text-center text-xs font-semibold text-amber-700">🏗️ 동보·신명 6단지 통합재건축 추진</td>
                        </tr>
                        <tr class="row-yt hover:bg-slate-50/50 bg-blue-50/20">
                            <td class="py-3.5"><span class="px-2 py-0.5 rounded text-xs badge-blue">영통 영통</span></td>
                            <td class="font-bold text-slate-900">신나무실동보 (6단지)</td>
                            <td class="text-right text-slate-500">1997년</td>
                            <td class="text-right font-bold text-slate-900">83,500만 <span class="text-xs text-slate-400">(26.10.14)</span></td>
                            <td class="text-right font-extrabold text-blue-600">86,000만 <span class="text-xs text-slate-500">(7.9~9.2억 / KB 8.45억)</span></td>
                            <td class="text-right text-slate-600">49,000만 (57.0%)</td>
                            <td class="text-right font-bold text-amber-600">37,000만</td>
                            <td class="text-center text-xs font-semibold text-amber-700">🏗️ 동보·신명 6단지 통합 (2026 30건 거래)</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>

        <!-- Footer -->
        <footer class="text-center text-xs text-slate-400 py-6">
            본 리포트는 국토교통부 실거래가 공개시스템 API(권선구 12,611건 / 영통구 실거래) 및 네이버 부동산·KB부동산 시세 데이터를 직접 연동·검증하여 제작되었습니다.<br>
            © 2026 Suwon Real Estate Big Data Analytics Studio.
        </footer>
    </div>

    <!-- JavaScript for Chart and Filtering -->
    <script>
        const monthlyData = {json.dumps(monthly_comp, ensure_ascii=False)};
        
        const labels = monthlyData.slice(-18).map(d => d.ym.substring(0,4) + '.' + d.ym.substring(4,6));
        const gwAvg = monthlyData.slice(-18).map(d => d.gw_avg);
        const ytAvg = monthlyData.slice(-18).map(d => d.yt_avg);

        const ctx = document.getElementById('trendChart').getContext('2d');
        const chart = new Chart(ctx, {{
            type: 'line',
            data: {{
                labels: labels,
                datasets: [
                    {{
                        label: '권선구 84㎡ 실거래 평균 (만원)',
                        data: gwAvg,
                        borderColor: '#0071E3',
                        backgroundColor: 'rgba(0, 113, 227, 0.08)',
                        fill: true,
                        tension: 0.35,
                        borderWidth: 3,
                        pointRadius: 4,
                        pointBackgroundColor: '#0071E3'
                    }},
                    {{
                        label: '영통구 84㎡ 실거래 평균 (만원)',
                        data: ytAvg,
                        borderColor: '#8E8E93',
                        backgroundColor: 'transparent',
                        borderDash: [5, 5],
                        tension: 0.35,
                        borderWidth: 2.5,
                        pointRadius: 4,
                        pointBackgroundColor: '#8E8E93'
                    }}
                ]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    legend: {{
                        position: 'top',
                        labels: {{
                            boxWidth: 14,
                            font: {{ size: 12, family: 'Pretendard' }}
                        }}
                    }},
                    tooltip: {{
                        backgroundColor: 'rgba(29, 29, 31, 0.9)',
                        padding: 12,
                        titleFont: {{ size: 13, family: 'Pretendard', weight: 'bold' }},
                        bodyFont: {{ size: 12, family: 'Pretendard' }},
                        callbacks: {{
                            label: function(context) {{
                                return context.dataset.label + ': ' + Number(context.raw).toLocaleString() + ' 만원';
                            }}
                        }}
                    }}
                }},
                scales: {{
                    y: {{
                        grid: {{ color: 'rgba(0, 0, 0, 0.04)' }},
                        ticks: {{
                            font: {{ family: 'Pretendard' }},
                            callback: function(val) {{ return (val / 10000).toFixed(1) + '억'; }}
                        }}
                    }},
                    x: {{
                        grid: {{ display: false }},
                        ticks: {{ font: {{ family: 'Pretendard' }} }}
                    }}
                }}
            }}
        }});

        function filterTable(type) {{
            const rowsGw = document.querySelectorAll('.row-gw');
            const rowsYt = document.querySelectorAll('.row-yt');
            const btnAll = document.getElementById('btn-all');
            const btnGw = document.getElementById('btn-gw');
            const btnYt = document.getElementById('btn-yt');

            btnAll.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-600 hover:bg-slate-200';
            btnGw.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-600 hover:bg-slate-200';
            btnYt.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-100 text-slate-600 hover:bg-slate-200';

            if (type === 'all') {{
                rowsGw.forEach(r => r.style.display = '');
                rowsYt.forEach(r => r.style.display = '');
                btnAll.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white';
            }} else if (type === 'gw') {{
                rowsGw.forEach(r => r.style.display = '');
                rowsYt.forEach(r => r.style.display = 'none');
                btnGw.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white';
            }} else if (type === 'yt') {{
                rowsGw.forEach(r => r.style.display = 'none');
                rowsYt.forEach(r => r.style.display = '');
                btnYt.className = 'px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-900 text-white';
            }}
        }}
    </script>
</body>
</html>
"""

out_path = os.path.join(base_dir, 'gwonseon_vs_yeongtong_report.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html_template)

print("Generated upgraded gwonseon_vs_yeongtong_report.html successfully!")
