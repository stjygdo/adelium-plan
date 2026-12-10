# 업체용 페이지 만들기: index.html에서 요구사항 화면만 남긴 파일을 만든다.
# 사용: python3 tools/build-vendor.py index.html <출력 경로>
# 부부용 화면(index.html)을 고친 뒤 이 스크립트를 다시 돌려 업체용 저장소에 올리면 화면이 똑같이 유지된다.
import re, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

# 1) 자금 계획·인테리어 화면(p0, p1)과 탭·점 표시 지우기
a = s.index('<div class="tabs">'); b = s.index('<div class="panel" id="p2">')
s = s[:a] + '<div class="swiper" id="sw">\n' + s[b:]
s = re.sub(r'<div class="dots">.*?</div>\n', '', s, count=1)

# 2) 자금·인테리어·부부 저장 코드 지우기 (요구사항 코드와 업체용 보기 코드만 남김)
DROP = ['memoState', 'iotState', 'cvState', 'let store={};', 'renderMeet', "adelium-tab", "includes('연결 중')", '모든 기기 공유 저장']
def keep(m):
    body = m.group(0)
    if any(k in body for k in DROP): return ''
    if re.fullmatch(r'<script>\s*</script>', body): return ''
    return body
s = re.sub(r'<script[^>]*>.*?</script>\n?', keep, s, flags=re.S)

# 3) 업체용 보기 코드가 Firebase를 스스로 연결하게 함
s = s.replace('import { initializeApp, getApps }', 'import { initializeApp }')
s = s.replace('getFirestore(getApps()[0])', 'getFirestore(initializeApp({apiKey:"AIzaSyAqcVAUFN154jqSID14RCPHFiUdvCuugFI",authDomain:"adelium-plan.firebaseapp.com",projectId:"adelium-plan",storageBucket:"adelium-plan.firebasestorage.app"}))')

# 4) 열쇠 없이 들어오면 안내만 보여 줌
s = s.replace("if(window.VENDOR)document.documentElement.classList.add('vendor','vload');",
  "document.documentElement.classList.add('vendor','vload');\n"
  "if(!window.VENDOR)addEventListener('DOMContentLoaded',()=>{document.body.innerHTML='<p style=\"padding:40px 20px;text-align:center;font-size:16px\">🔒 받은 링크 전체로 들어와 주세요.</p>'});")
s = re.sub(r'<title>.*?</title>', '<title>인테리어 체크리스트</title>', s, count=1)
s = s.replace('<h1>📋 인테리어 요구사항</h1>', '<h1>📋 인테리어 체크리스트</h1>', 1)
s = s.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
for bad in ['갈아타기', '자금 계획', '농성', 'mainState', 'interiorState']:
    if bad in s: print('주의: 남은 낱말', bad, s.count(bad))
open(out, 'w', encoding='utf-8').write(s)
print('ok', len(s))
