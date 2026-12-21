"""Generate matching text and phone-width PDF editions without a math renderer."""
from pathlib import Path
from fractions import Fraction
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
import subprocess

pages=[
('The recurrence theorem',[
('p','Choose an integer u at least 3 that leaves remainder 3 when divided by 4. The first choices are 3, 7, 11 and 15.'),
('h','Build the sequence'),
('f','S(0) = 1\nS(1) = u\nS(j+2) = 2u × S(j+1) − S(j)'),
('p','Here j starts at zero. Choose any integer k at least zero and set r = 3^k. So r can be 1, 3, 9, 27, and so on. Choose any integer m greater than r.'),
('h','What the construction proves'),
('f','n = S(m) − S(r) + 1\n4/n = 1/x + 1/y + 1/z'),
('p','For every such n, the proof gives positive integers x, y and z. The general Erdős–Straus conjecture for every integer n at least 2 remains open.'),
('h','Example'),
('p','For u = 3, k = 0 and m = 5, the sequence begins 1, 3, 17, 99, 577, 3363. This gives n = 3363 − 3 + 1 = 3361.'),
('f','4/3361 = 1/865 + 1/29410\n         + 1/19769402')]),
('How the proof works',[
('p','Let T(j, v) be term j of the sequence with starting value v. Then S(j) = T(j, u).'),
('h','Why the sequence factors'),
('p','Put w = u + sqrt(u² − 1). Substitution into the recurrence gives the first identity below. The next two follow by taking powers and multiplying.'),
('f','S(j) = (w^j + w^(−j))/2\nT(a, S(b)) = S(a × b)\n2 × S(a) × S(b)\n  = S(a+b) + S(|a−b|)'),
('p','Here |a−b| means the absolute difference. The first formula also shows that S(j) increases strictly, so n is at least 2.'),
('h','Remainders modulo 8'),
('p','Since u is odd, u² leaves remainder 1 modulo 8. The recurrence then alternates between the remainders of 1 at even indices and u at odd indices.'),
('h','Case 1 / Even m'),
('p','Since r is odd, n leaves remainder 3 modulo 4. Take the following integers.'),
('f','x = (n+1)/4\ny = z = 2 × n × x'),
('p','They work because 4x = n+1.')]),
('An odd multiple of r',[
('h','Case 2 / Odd m divisible by r'),
('p','Set t = m/r, U = S(r) and s = 2U − 1. Put A = (t−1)/2 and B = (t+1)/2. The product identity gives'),
('f','n+s = T(t, U) + U\n    = 2 × T(A, U) × T(B, U).'),
('p','Exactly one of A and B is even. Call it e. Let h be the largest power of two dividing e, so e/h is odd. Set D = T(h, U) and b = 2D.'),
('p','The recurrence makes T(j, v) an odd polynomial in v with integer coefficients whenever j is odd. Thus T(e, U) = T(e/h, D) is divisible by D. It follows that q = (n+s)/b is an integer.'),
('h','Why doubling works'),
('f','2 × T(2, v) + 1\n  = (2v − 1) × (2v + 1)'),
('p','Repeated doubling from U shows that s divides 2D+1. Since bq = n+s, this implies s divides n+q.'),
('p','Modulo 4, D leaves remainder 1 and (n+s)/2 leaves remainder 3. So q leaves remainder 3, while n leaves remainder 1. Since s is odd, 4s divides n+q.'),
('f','M = (n+q)/(4s)\n(x, y, z) = (bnM, sM, bsM)'),
('p','Juxtaposition means multiplication. The equation follows from 4bsM = bn + n + s.')]),
('The remaining odd indices',[
('h','Case 3 / Odd m not divisible by r'),
('p','Let d be the largest power of three dividing m. Because r is a power of three that does not divide m, the integer r/d is divisible by 3, while m/d is not.'),
('f','V = S(d)\nq = 2V + 1'),
('p','The index d is odd. Therefore V leaves remainder 3 modulo 4, so q leaves remainder 7 modulo 8.'),
('h','A repeating pattern'),
('p','Modulo q, we have 2V equal to −1. The recurrence for T(j, V) therefore repeats the three values 1, −1/2 and −1/2. Division by two is valid modulo q because q is odd.'),
('p','By the composition identity, S(m) and S(r) are terms at indices m/d and r/d with starting value V. They are −1/2 and 1 modulo q, respectively. Thus q divides 2n+1.'),
('f','b = (2n+1)/q\nM = (q+1)/8\n(x, y, z) = (Mb, 2Mn, 2Mbn)'),
('p','The identity 8Mb = 2n+1+b verifies the equation.'),
('h','Conclusion'),
('p','The three cases cover every allowed m. Each construction gives three positive integer denominators.')])]
for name,file in [('Body','open-sans/OpenSans-Regular.ttf'),('Bold','open-sans/OpenSans-Bold.ttf'),('Mono','dejavu/DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/'+file))
title='Erdős–Straus  /  A recurrence family'
txt=title+'\n\n'+'\n\n'.join(f'{i}. {head}\n\n'+'\n\n'.join(v for _,v in blocks) for i,(head,blocks) in enumerate(pages,1))+'\n'
txt=txt.replace('×','*').replace('−','-').replace('²','^2').replace('... .','...').replace('Erdős–Straus','Erdos-Straus')
assert txt.isascii()
Path('Recurrence-mobile.txt').write_text(txt)
W,H=360,754
cv=Canvas('Recurrence-mobile.pdf',pagesize=(W,H))
cv.setTitle(title)
navy='#132E46'
teal='#00665D'
for i,(head,blocks) in enumerate(pages,1):
    def line(x,y,value,font='Body',size=14,col=navy):
        assert pdfmetrics.stringWidth(value,font,size)+x<=W-16,(i,value)
        cv.setFillColor(col)
        cv.setFont(font,size)
        cv.drawString(x,H-y,value)
    line(20,30,'ERDŐS–STRAUS    /    RESEARCH DRAFT','Bold',10,teal)
    line(306,30,f'{i} / 4','Bold',11,teal)
    cv.setStrokeColor('#9AC8C2')
    cv.line(20,H-42,W-20,H-42)
    line(20,75,head,'Bold',21)
    y=89
    for kind,v in blocks:
        if kind=='f':
            rows=v.splitlines()
            height=19*len(rows)+14
            cv.setFillColor('#E7F5F2')
            cv.roundRect(20,H-y-height,320,height,7,fill=1,stroke=0)
            for j,row in enumerate(rows):
                line(30,y+21+19*j,row,'Mono',14)
            y+=height+9
        if kind=='p':
            for row in simpleSplit(v,'Body',14,320):
                line(20,y+14,row)
                y+=19
            y+=9
        if kind=='h':
            line(20,y+18,v,'Bold',15,teal)
            y+=26
    print(i,'bottom',y)
    assert y<H-4
    cv.showPage()
cv.save()
assert Fraction(4,3361)==sum(Fraction(1,j) for j in [865,29410,19769402])
content=subprocess.check_output(['pdftotext','-layout','Recurrence-mobile.pdf','-'],text=True)
for _,blocks in pages:
    for kind,v in blocks:
        if kind=='f':
            assert ''.join(v.split()) in ''.join(content.split()),v
