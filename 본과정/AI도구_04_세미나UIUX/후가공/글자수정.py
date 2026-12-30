# 4-1 후가공: AI 생성 이미지의 깨진 글자와 실제 회사 정보로 보이는 글자를 배경색으로 덮고 새 글자를 쓴다.
# 입력: ui/원본/*.jpg, 출력: ui/화면1_메인.jpg, ui/화면3_상세.jpg
# 참고: 저장소의 ui/원본/상세_v1.jpg는 실제 정보로 보이는 부분을 모자이크로 가린 상태라, 다시 실행하면 덮는 배경색이 처음과 조금 다를 수 있다.
# 글자 크기 기준 문자열(fit의 첫 인자)은 원래 글자와 같은 글자 수의 임의 문자열로 바꿔 두었다.
from PIL import Image, ImageDraw, ImageFont
import os
BASE=os.path.dirname(os.path.abspath(__file__))
# 글꼴: Pretendard (SIL OFL), https://github.com/orioncactus/pretendard
F=os.environ.get('PRETENDARD_DIR','/tmp/fonts/pre/public/static')+'/Pretendard-%s.otf'
def fit(ref,w,wt):
    for s in [x/2 for x in range(16,60)]:
        f=ImageFont.truetype(F%wt,round(s)) if False else ImageFont.truetype(F%wt,int(s))
        if f.getlength(ref)>=w: return f
    return f
def put(d,im,box,text,font,color,pad=2):
    x0,y0,x1,y1=box
    bg=im.getpixel((x1+4 if x1+4<im.width else x0-4,y0-3))
    d.rectangle((x0-pad,y0-pad-1,x1+pad,y1+pad+1),fill=bg)
    bb=font.getbbox(text)
    # align: left x0, vertical center
    cy=(y0+y1)/2; th=bb[3]-bb[1]
    d.text((x0-bb[0], cy-th/2-bb[1]),text,font=font,fill=color)
D=os.path.join(BASE,'..','ui')+'/'
# main
im=Image.open(D+'원본/메인_v3_Gemini_16x9.jpg').convert('RGB'); d=ImageDraw.Draw(im)
f=fit('조회 완료',46,'Regular'); put(d,im,(481,582,525,592),'조회 필요',f,(71,79,90))
im.save(D+'화면1_메인.jpg')
# detail
im=Image.open(D+'원본/상세_v1.jpg').convert('RGB'); d=ImageDraw.Draw(im)
lab=fit('사업자등록번호',77,'Regular'); val=fit('가나다',37,'Medium'); bold=fit('(주)가나다라마바사 여의도역점',180,'Bold')
dark=(17,24,39)
put(d,im,(831,553,1010,567),'(주)가상커피 여의도점',bold,dark)
put(d,im,(984,585,1026,596),'대표자명',lab,(79,80,84))
put(d,im,(831,605,920,618),'123-45-67890',val,dark)
put(d,im,(984,605,1020,618),'홍길동',val,dark)
put(d,im,(831,657,1037,670),'서울특별시 가상구 예시로 12',val,dark)
im.save(D+'화면3_상세.jpg')
im=Image.open(D+'화면3_상세.jpg').convert('RGB'); d=ImageDraw.Draw(im)
put(d,im,(1131,585,1184,596),'업종 / 업태',lab,(79,80,84))
im.save(D+'화면3_상세.jpg')
im=Image.open(D+'화면3_상세.jpg').convert('RGB'); d=ImageDraw.Draw(im)
d.rectangle((1286,657,1289,671),fill=(233,243,252)); im.save(D+'화면3_상세.jpg')
