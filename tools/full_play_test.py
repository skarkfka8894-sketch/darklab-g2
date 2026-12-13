import asyncio
from playwright.async_api import async_playwright
import os,sys
SH=os.environ.get('SH','/tmp/shots/')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=await b.new_page(viewport={'width':1180,'height':820})
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    await pg.add_init_script('window.__READSEC=0'); await pg.goto('http://localhost:8765/index.html?ban=2-1'); await pg.wait_for_timeout(800)
    await pg.click('#startBtn'); await pg.wait_for_timeout(300)
    for _ in range(3):
      await pg.click('#nx'); await pg.wait_for_timeout(200)
    await pg.click('#goBtn'); await pg.wait_for_timeout(1500)
    W=pg.wait_for_timeout
    async def ws():  # 학습지 팝업 닫기
      for _ in range(3):
        if await pg.is_visible('#ws.on'):
          await pg.wait_for_selector('#wsok:not([disabled])',timeout=8000); await pg.click('#wsok'); await W(400)
    async def spot(label):
      await pg.locator('.spot',has_text=label).first.click(); await W(1100)
    async def back(): await ws(); await pg.click('#back'); await W(1100)
    async def cont():
      if await pg.is_visible('#x2'): await pg.click('#x2'); await W(700)
    async def choose(t): await pg.locator('.opt',has_text=t).first.click(); await W(400)
    await pg.click('#x'); await W(500)
    await pg.screenshot(path=SH+'31_hall_dots.png')
    await spot('복도 끝 문'); await spot('과학실 문'); await pg.click('#x'); await W(2200); await ws()
    # 교탁: 일부러 틀리기
    await spot('교탁'); await spot('출석부')
    await choose('풍선이 자석이라서'); await W(1200); await pg.screenshot(path=SH+'10_wrong1.png')
    await W(4200); await choose('풍선 속 공기'); await W(1500); await pg.screenshot(path=SH+'11_wrong2.png')
    await W(10500); await choose('전기를 띠어서'); await cont()
    await pg.screenshot(path=SH+'dbg1.png'); await pg.click('.pick',force=True); await W(500); await pg.screenshot(path=SH+'dbg2.png')
    await back()
    # 사물함
    await spot('사물함'); await spot('실험복'); await choose('서로 밀어낸다'); await cont()
    await pg.click('.it[data-k=flashlight]'); await W(300); await pg.click('#hold'); await W(600)
    await spot('아래 칸'); await pg.click('#x'); await W(700)
    await pg.click('.pick',force=True); await W(800); await pg.screenshot(path=SH+'12_journal.png'); await pg.click('#x'); await W(500)
    await back()
    # 칠판
    await spot('칠판'); await W(2600); await pg.screenshot(path=SH+'13_board.png')
    await spot('칠판'); await choose('자기장이 생겨서'); await cont(); await ws()
    await back()
    # 배전반
    await spot('배전반'); await spot('배전반 문'); await spot('차단기'); await W(400)
    await pg.screenshot(path=SH+'14_match_start.png')
    for k in ['전류','전압','저항','대전','전기력','자기장']:
      await pg.click(f'.mcell.L[data-k="{k}"]'); await pg.click(f'.mcell.R[data-k="{k}"]'); await W(150)
    await pg.screenshot(path=SH+'15_match_done.png'); await W(800); await pg.click('#x'); await W(800); await ws()
    await back(); await pg.screenshot(path=SH+'16_lab_red.png')
    # 실험대
    await spot('실험대'); await spot('회로판'); await choose('꺼진다'); await cont(); await W(400)
    for t in ['전지 (−)극','스위치','전구','전지 (+)극']:
      await pg.locator('.chip',has_text=t).first.click(); await W(200)
    await cont(); await W(500)
    await pg.screenshot(path=SH+'17_maze.png')
    # 미로 풀기: 칸 벽을 읽어 길 찾기
    path=await pg.evaluate('''()=>{const cs=[...document.querySelectorAll('.mz')];const cols=8;
      const W=cs.map(c=>{const g=getComputedStyle(c);return{n:parseInt(g.borderTopWidth),e:parseInt(g.borderRightWidth),s:parseInt(g.borderBottomWidth),w:parseInt(g.borderLeftWidth)}});
      const a=2*cols,b=2*cols+cols-1,prev={[a]:-1},q=[a];while(q.length){const c=q.shift();if(c===b)break;
      for(const [d,n] of [['n',c-cols],['e',c+1],['s',c+cols],['w',c-1]])if(!W[c][d]&&!(n in prev)){prev[n]=c;q.push(n)}}
      const p=[];for(let c=b;c!==-1;c=prev[c])p.unshift(c);
      return p.map(i=>{const r=cs[i].getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})}''')
    await pg.mouse.move(*path[0]); await pg.mouse.down()
    for x,y in path[1:]:
      await pg.mouse.move(x,y,steps=6)
    await pg.screenshot(path=SH+'18_maze_done.png'); await pg.mouse.up(); await W(900)
    await pg.click('#x'); await W(500); await ws()
    # 오른쪽 서랍
    await spot('오른쪽 서랍'); await pg.fill('#inp','2'); await pg.click('#chk'); await W(400); await cont(); await W(1600); await ws()
    await pg.screenshot(path=SH+'19_drawerR.png')
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(400)
    await back(); await spot('아래 서랍')
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(400)
    await back(); await back()
    # 뒷문
    await pg.click('.it[data-k=key_dark]'); await W(300); await pg.click('#hold'); await W(500)
    await spot('뒷문'); await W(400)
    await pg.fill('#inp','5'); await pg.click('#chk'); await W(400); await cont(); await W(600)
    await pg.click('#x'); await W(2400); await ws()
    await pg.mouse.move(700,420); await W(300)
    await pg.screenshot(path=SH+'50_dark.png')
    await spot('광학 선반')
    await spot('색 필터'); await choose('빨강'); await choose('초록'); await choose('파랑'); await pg.click('#chk'); await W(500); await cont(); await ws()
    await spot('렌즈'); await choose('실제보다 크게'); await cont()
    await spot('프리즘'); await choose('여러 가지 색'); await cont()
    await pg.screenshot(path=SH+'51_shelf.png'); await back()
    await spot('벽 거울'); await pg.screenshot(path=SH+'dbg_m.png'); await pg.locator('.spot >> nth=0').click(position={'x':60,'y':60}); await W(1100); await choose('실제와 같다'); await cont(); await back()
    await spot('벽 거울'); await W(500); await pg.screenshot(path=SH+'52_ghost.png'); await back()
    await spot('실험대 위 상자'); await spot('자물쇠 걸린 상자'); await pg.fill('#inp','35°'); await pg.click('#chk'); await W(400); await cont(); await W(1600)
    await pg.screenshot(path=SH+'53_box.png')
    for _ in range(3):
      await pg.click('.pick >> nth=0',force=True); await W(900)
      if await pg.is_visible('#veil.on'): await pg.click('#x'); await W(500)
    await back()
    await spot('광학 실험대'); await choose('곧게'); await cont()
    await spot('어수선한 구석'); await W(300)
    await pg.mouse.move(500,500)
    for i in range(5):
      await pg.click(f'.hgt[data-i="{i}"]',force=True); await W(250)
    await pg.screenshot(path=SH+'54_hidden.png'); await W(900); await pg.click('#x'); await W(600)
    await spot('철문'); await spot('빛 감지기'); await W(300)
    await pg.screenshot(path=SH+'55_reflect0.png')
    for k in ['2,1','2,4','5,4']:
      await pg.locator(f'.mir[data-k="{k}"]').click(); await W(250)
    await pg.screenshot(path=SH+'56_reflect1.png'); await W(1200); await pg.click('#x'); await W(500); await ws()
    await pg.screenshot(path=SH+'57_door_on.png')
    await spot('손잡이'); await pg.fill('#inp','6'); await pg.click('#chk'); await W(400); await cont(); await W(600)
    await pg.click('#x'); await W(2400); await ws()
    await pg.screenshot(path=SH+'60_bc.png')
    await spot('왼쪽 스피커'); await pg.locator('.spot >> nth=0').click(position={'x':40,'y':40}); await W(900); await choose('떨리기'); await cont(); await back()
    await spot('믹서'); await spot('음량 손잡이'); await choose('진폭'); await cont()
    await pg.evaluate("""()=>{window.__seq=[];
      new MutationObserver(ms=>{for(const m of ms){const t=m.target;const sm=document.querySelector('#sm');if(t.classList&&t.classList.contains('pad')&&t.classList.contains('on')&&!(m.oldValue||'').split(' ').includes('on')&&sm&&sm.textContent.startsWith('잘'))window.__seq.push(+t.dataset.i)}})
      .observe(document.body,{subtree:true,attributes:true,attributeFilter:['class'],attributeOldValue:true})}""")
    await spot('소리 버튼들')
    for r in range(4):
      await pg.wait_for_function("document.querySelector('#sm').textContent.startsWith('잘')",timeout=15000)
      await pg.wait_for_function("document.querySelector('#sm').textContent.startsWith('이제')",timeout=15000)
      seq=await pg.evaluate('window.__seq.splice(0)'); print('r',r,seq,await pg.evaluate("document.querySelector('#say').textContent"))
      for v in seq:
        await pg.click(f'.pad[data-i="{v}"]'); await W(320)
      if r==1: await pg.screenshot(path=SH+'61_simon.png')
      await W(600)
    await W(1500); print('simon',await pg.evaluate('S.flags.simon')); await pg.click('#x'); await W(500); await ws()
    await spot('모니터 화면'); await W(500); await pg.screenshot(path=SH+'61b_wave2.png')
    for t in ['㉡','㉣','㉢','㉠']:
      await pg.locator('.chip',has_text=t).first.click(); await W(250)
    await W(400); await cont(); await ws(); await back()
    await spot('책상 서랍'); await spot('자물쇠 걸린 서랍'); await pg.fill('#inp','440Hz'); await pg.click('#chk'); await W(400); await cont(); await W(1700)
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(600)
    await pg.screenshot(path=SH+'61c_drawer.png')
    await spot('서랍 바닥 글씨'); await W(400); await pg.screenshot(path=SH+'61d_note.png'); await pg.fill('#inp','파동'); await pg.click('#chk'); await W(400); await cont(); await ws()
    await back()
    await spot('책상 위 마이크'); await W(400); await pg.screenshot(path=SH+'61e_mic.png'); await choose('에너지를 전달'); await cont(); await ws()
    await spot('카세트 플레이어'); await spot('카세트 플레이어'); await pg.click('#x'); await W(500)
    for k in ['battery','tape']:
      await pg.click(f'.it[data-k={k}]'); await W(300); await pg.click('#hold'); await W(400)
      await pg.locator('.spot >> nth=0').click(); await W(900)
    await pg.screenshot(path=SH+'62_tape.png'); await pg.click('#x'); await W(500)
    await choose('매질'); await cont(); await back()
    await spot('창문'); await W(400); await pg.screenshot(path=SH+'63_window.png')
    await pg.locator('.spot >> nth=0').click(position={'x':30,'y':30}); await W(900); await choose('빛이 소리보다'); await cont()
    await spot('창틀 빗물'); await W(400); await pg.screenshot(path=SH+'63b_puddle.png'); await choose('제자리에서'); await cont(); await back()
    await pg.click('.it[data-k=fork]'); await W(300); await pg.click('#hold'); await W(400)
    await spot('스탠드 마이크'); await W(900); await pg.screenshot(path=SH+'64_wave.png')
    await choose('B ('); await cont(); await ws()
    await spot('복도로 나가는 문'); await pg.fill('#inp','7'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await pg.screenshot(path=SH+'70_gh.png')
    # 계단 문 먼저 (막힘 확인)
    await spot('계단 문'); await W(300); await pg.screenshot(path=SH+'71_gate_block.png'); await pg.click('#x'); await W(500)
    await spot('화분 선반'); await pg.screenshot(path=SH+'72_pots.png')
    await spot('바싹 마른 화분'); await choose('이산화 탄소'); await pg.locator('.opt',has_text='물').first.click(); await W(200); await pg.click('#chk'); await W(500); await cont(); await W(600)
    await pg.screenshot(path=SH+'73_pots2.png')
    await spot('고개 돌린 화분'); await choose('호흡만'); await cont(); await back()
    await spot('유리벽'); await spot('김 서린 유리'); await choose('빛의 세기'); await choose('이산화 탄소의 농도'); await choose('온도'); await pg.click('#chk'); await W(500); await cont(); await back()
    await spot('원예 도구함'); await spot('자물쇠'); await choose('적당한 양의 물'); await choose('알맞은 온도'); await pg.click('#chk'); await W(500); await cont(); await W(1800)
    await pg.screenshot(path=SH+'74_cab_open.png')
    await spot('기대 놓은 판자'); await choose('녹말'); await cont()
    await spot('칸마다 꽂힌 카드'); await W(800); await pg.screenshot(path=SH+'75_mem_show.png'); await W(2600)
    ks=await pg.evaluate("[...document.querySelectorAll('.mc')].map(e=>e.textContent.trim())")
    grp={}
    for j,k in enumerate(ks): grp.setdefault(k,[]).append(j)
    for k,(a,b) in grp.items():
      await pg.click(f'.mc[data-i="{a}"]'); await W(150); await pg.click(f'.mc[data-i="{b}"]'); await W(250)
    await W(1500); print('memory',await pg.evaluate('S.flags.memory')); await pg.click('#x'); await W(500); await ws(); await pg.click('.pick',force=True); await W(600); await back()
    await spot('현미경'); await spot('접안렌즈'); await pg.click('#x'); await W(400)
    await pg.click('.it[data-k=mirror]'); await W(300); await pg.click('#hold'); await W(400)
    await spot('깨진 반사경'); await pg.click('#x'); await W(900); await pg.screenshot(path=SH+'76_micro.png')
    await pg.fill('#inp','엽록체'); await pg.click('#chk'); await W(400); await cont(); await ws(); await back()
    await spot('계단 문'); await pg.fill('#inp','8'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await pg.screenshot(path=SH+'80_nurse.png')
    await spot('커튼 친 침대'); await pg.screenshot(path=SH+'81_bed.png'); await back()
    await spot('벽 포스터'); await spot('호흡 기관 포스터')
    for t in ['코','숨관','숨관가지','허파꽈리']:
      await pg.locator('.chip',has_text=t).filter(has_not_text='가지' if t=='숨관' else 'zzz').first.click(); await W(250)
    await W(400); await cont(); await ws(); await back()
    await spot('보건 책상'); await pg.screenshot(path=SH+'82_desk.png')
    await pg.click('.pick',force=True); await W(600)
    await spot('귀 체온계'); await choose('36.5'); await cont()
    await spot('기록지'); await W(500); await pg.screenshot(path=SH+'83_sort.png')
    R={'코':'호흡','숨관':'호흡','숨관가지':'호흡','허파':'호흡','콩팥':'배설','오줌관':'배설','방광':'배설','요도':'배설'}
    for _ in range(8):
      t=(await pg.text_content('#sc')).strip(); await pg.click(f'.sortbtns button[data-k="{R[t]}"]'); await W(200)
    await W(1200); print('sort',await pg.evaluate('S.flags.sort')); await pg.click('#x'); await W(500); await ws(); await back()
    await spot('커튼 친 침대'); await pg.screenshot(path=SH+'84_shadow.png')
    await spot('커튼 뒤 그림자'); await choose('갈비뼈는 올라가고'); await cont()
    await pg.click('.it[data-k=stethoscope]'); await W(300); await pg.click('#hold'); await W(400)
    await spot('커튼 뒤 그림자'); await choose('산소'); await cont(); await W(3600); await pg.click('#x'); await W(600); await back()
    await spot('약품장'); await spot('자물쇠'); await pg.fill('#inp','콩팥'); await pg.click('#chk'); await W(400); await cont(); await W(1700)
    await pg.screenshot(path=SH+'85_cab_open.png')
    await spot('갈색 약병'); await choose('요소'); await cont(); await W(500)
    await pg.screenshot(path=SH+'86_key.png')
    await pg.click('.pick',force=True); await W(600); await back()
    await spot('뒷문'); await pg.fill('#inp','6'); await pg.click('#chk'); await W(400); await cont(); await W(700)
    await pg.click('#x'); await W(2200); await ws()
    await pg.screenshot(path=SH+'90_prep.png')
    await spot('인체 모형'); await pg.screenshot(path=SH+'91_model.png'); await spot('텅 빈 가슴'); await pg.click('#x'); await W(400); await back()
    await spot('표본장'); await spot('누런 액체 병'); await choose('포도당'); await cont(); await W(500)
    await pg.screenshot(path=SH+'92_jars.png'); await pg.click('.pick',force=True); await W(600); await back()
    await W(3200); await pg.screenshot(path=SH+'93b_after_scare.png'); await pg.click('#x'); await W(600)
    await pg.screenshot(path=SH+'93_moved.png')
    await spot('실험 책상'); await W(600)
    for k in ['아밀레이스','펩신','트립신','라이페이스','융털','큰창자']:
      await pg.click(f'.mcell.L[data-k="{k}"]'); await pg.click(f'.mcell.R[data-k="{k}"]'); await W(150)
    await W(1200); await pg.click('#x'); await W(600)
    await spot('서랍장'); await spot('자물쇠'); await choose('산소와 영양소'); await cont(); await W(1700)
    await pg.screenshot(path=SH+'94_drawer.png')
    for _ in range(2):
      await pg.click('.pick >> nth=0',force=True); await W(600)
    await back()
    await spot('인체 모형')
    async def put(k,area):
      await pg.click(f'.it[data-k={k}]'); await W(300); await pg.click('#hold'); await W(400)
      await spot(area); await W(700)
    await put('heart','텅 빈 가슴')
    for t in ['좌심실','대동맥','온몸의 모세혈관','대정맥','우심방']:
      await pg.locator('.chip',has_text=t).first.click(); await W(200)
    await W(400); await cont(); await ws()
    await put('lung','텅 빈 가슴'); await choose('적혈구'); await cont()
    await put('stomach','텅 빈 배')
    for t in ['입','식도','위','작은창자','큰창자','항문']:
      await pg.locator('.chip').filter(has_text=t).filter(has_not_text='창자' if t=='위' else 'zzz').first.click(); await W(200)
    await W(400); await cont()
    await put('liver','텅 빈 배'); await choose('쓸개즙'); await cont(); await W(900)
    await pg.screenshot(path=SH+'95_model_full.png')
    await pg.click('#x'); await W(500); await ws(); await back()
    await spot('복도로 나가는 문')
    FINAL=os.environ.get('FINAL','8')
    for i in range(12):
      await pg.wait_for_selector('#inp:not([disabled])',timeout=9000)
      await pg.fill('#inp',['9','567869'][i%2]); await pg.click('#chk'); await W(300)
      dis=await pg.evaluate("document.querySelector('#inp').disabled")
      if i==11: await pg.screenshot(path=SH+'95b_wrong12.png'); print('wrong12 locked input:',dis, 'wrongs',await pg.evaluate('S.wrongs.GATE6'))
    await pg.wait_for_selector('#inp:not([disabled])',timeout=9000)
    await pg.fill('#inp',FINAL); await pg.click('#chk'); await W(400)
    print('GATE6 solved after 12 wrong:',await pg.evaluate('!!S.solved.GATE6'))
    await cont(); await W(900)
    print('win shown:',await pg.is_visible('#win'))
    await pg.screenshot(path=SH+'96_final.png')
    print('slots',await pg.evaluate("[...document.querySelectorAll('#slots span')].map(e=>e.textContent).join('')"))
    print('bag',await pg.evaluate("S.bag.join(',')"))
    print('errors',errs)
asyncio.run(main())
