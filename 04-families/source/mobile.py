"""Render a phone-width PDF and a matching ASCII text edition."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
import subprocess
pages=[
("More infinite families",[
("p","The Erdős–Straus conjecture asks for three positive integers x, y and z that satisfy"),
("f","4/n = 1/x + 1/y + 1/z"),
("p","for every integer n at least 2. This note proves the equation for several infinite families. The full conjecture remains open."),
("h","Fibonacci and Leonardo numbers"),
("p","Start F with 0 and 1. Each new term is the sum of the previous two. For every m at least 3, both families work."),
("f","F(m)       2, 3, 5, 8, 13, ...\n2F(m) − 1  3, 5, 9, 15, 25, ..."),
("p","The second row gives the Leonardo numbers greater than 1. Section 2 of the full paper goes further. Divide any positive Fibonacci or Lucas number by any other. Every whole number above 1 you get this way works too."),
("h","Binary geometric sums"),
("p","Write a row of at least two ones in binary. Put the same number of zeros between consecutive ones. Every integer you can make this way works, including 111, 10101 and 1001001 in binary."),
("h","What is established"),
("p","The following pages give the proofs for the two rows and for binary geometric sums. These are internally checked research drafts. Priority has not been established.")]),
("Three starting rules",[
("p","A triple lists the three denominators x, y and z. If a triple works for a divisor v of n, multiply its entries by n/v to get a triple for n."),
("h","1 / Easy inputs"),
("p","For 2 use (1, 2, 2). For 5 use (2, 4, 20). If n leaves remainder 3 after division by 4, put a = (n+1)/4 and take"),
("f","(a, 2na, 2na)."),
("h","2 / A divisor of n+1"),
("p","If q divides n+1 and is 3 modulo 4, set b = (n+1)/q and d = (q+1)/4. Take"),
("f","(bd, nd, nbd)."),
("p","This works since 4bd = n+1+b. It covers n equal to 2 modulo 3 by using q = 3."),
("h","3 / A divisor of (n+3)/4"),
("p","If x = (n+3)/4 is an integer, find a divisor q of x that is 2 modulo 3. Then take"),
("f","x\nnx(q+1)/3\nnx(q+1)/(3q)"),
("p","The last two reciprocals sum to 3/(nx), exactly what remains after subtracting 1/x from 4/n. Products such as nx mean n times x.")]),
("The Fibonacci proof",[
("p","Let L be the Lucas sequence starting at 2 and 1, with the same addition rule as F. For even j, the Fibonacci addition formulas give"),
("f","F(k)L(j) = F(k+j) + F(k−j)."),
("p","This follows by induction from the recurrences, or by the root formulas. Extending backwards gives F(−1) = 1."),
("h","Choose a Lucas divisor"),
("p","For positive even j, let d be the largest power of two dividing j. Then L(d) divides L(j). Indeed, L(id) starts at 2 and L(d), and each next term is L(d) times the last term minus the term before it. Every odd i gives a multiple of L(d)."),
("p","Starting at L(2) = 3 and doubling the index gives L(4) = 7 and L(8) = 47, using"),
("f","L(2d) = L(d)^2 − 2."),
("p","So L(d) is always 3 modulo 4, and for d at least 8 it is also 2 modulo 3."),
("h","Apply rule 2"),
("p","For odd m choose j as the even one of (m−1)/2 and (m+1)/2. Call the other k. For m equal to 2 modulo 4 use j = m/2−1 and k = m/2+1. In either case"),
("f","F(m) + 1 = F(k)L(j)."),
("p","Use rule 2 with q = L(d). If 4 divides m, then 3 divides F(m), so scale from 3 instead.")]),
("The Leonardo proof",[
("p","Let n = 2F(m) − 1. If F(m) is even, use rule 1. If F(m) is 3 modulo 4, use rule 2 with q = F(m). If F(m) is not 1 modulo 3, then n is a multiple of 3 or is 2 modulo 3. Both are solved."),
("h","The remaining indices"),
("p","Only F(m) equal to 1 modulo 12 remains. The Fibonacci residues modulo 12 repeat after 24 steps. The indices giving 1 are"),
("f","m = 1, 2, 7, 17, 23  (mod 24)."),
("p","Use the same j, k and d as on page 3. Then j is a multiple of 4, and"),
("f","x = (n+3)/4 = F(k)L(j)/2."),
("p","If 8 divides j, rule 3 works with q = L(d). This is odd and 2 modulo 3."),
("p","If j is 4 modulo 8 and 3 does not divide k, take q = F(k). Here k is 3, 5 or 6 modulo 8, so F(k) is 2 modulo 3. It is odd since 3 does not divide k. Both facts follow from the recurrence."),
("h","What is left"),
("p","For even m in the list, k is 2 modulo 12. For odd m, j equal to 4 modulo 8 and k divisible by 3 force m equal to 7 or −7 modulo 48. Page 5 handles exactly these cases.")]),
("Five remaining classes",[
("p","Choose h = m or −m so that h is 7 modulo 48. Since m is odd, F(h) = F(m). Reduce h modulo 240. The recurrence gives these five rows."),
("f","h       residue of n\n7       0 modulo 5\n55      −11 modulo 615\n103     −2 modulo 15\n151     7 modulo 15\n199     22 modulo 31 and\n        −3 modulo 28"),
("p","To check the table, start at (0,1) modulo each modulus and replace (a,b) by (b,a+b). The starting pair returns after 240 steps. Read 2a−1 at the listed step."),
("h","Use the row to get a triple"),
("p","At 7, scale from 5. For the next three rows take (a,c,q) as follows."),
("f","55    (11, 1, 615)\n103   (2, 1, 15)\n151   (1, 2, 15)"),
("p","Set b = (cn+a)/q and M = (q+1)/(4ac). Use (abM, acMn, bcMn), since 4abcM = cn+a+b."),
("p","At 199 set b = (7n+1)/31 and M = (n+31)/28. Use (7bnM, 7M, bM), since 28bM = bn+7n+1. All quotients are integers by the table. This completes the Leonardo proof.")]),
("Binary geometric sums",[
("p","Write R(m,U) for the sum of the first m powers of U, starting with 1. We want n = R(m,2^a) for any a at least 1 and m at least 2."),
("h","A divisibility fact"),
("p","If c and m are coprime, R(m,U) divides R(m,U^c). Indeed U^m equals 1 modulo R(m,U). The exponents 0, c, 2c and so on run through all residues modulo m once."),
("h","Choose a smaller input"),
("p","Begin with c = a. While c and m have a common factor, divide c by their greatest common divisor. Set A = a/c and U = 2^A. Now"),
("f","N = R(m,U) divides n.\nq = 2^(m+1) − 1 divides UN+1."),
("p","The first claim uses the divisibility fact. For the second, every prime in A divides m. Thus A is coprime to m+1, and the same fact for length m+1 and base 2 gives the claim."),
("h","Reduce the exponent"),
("p","Let y be the remainder of A divided by m+1. It lies between 1 and m. Since 2^(m+1) is 1 modulo q, the number 2^y × N + 1 is divisible by q. This supplies the divisor for the final step.")]),
("The binary construction",[
("p","Keep the notation from page 6. If y is smaller than m, take b = 1 and c = 2^y. If y = m, multiply the congruence by two to see that q divides N+2. Then take b = 2 and c = 1."),
("p","Both choices make the following integers."),
("f","M = (q+1)/(4bc)\nD = (cN+b)/q\nK = n/N"),
("p","Since 4MbcD = cN+b+D, a triple for n is"),
("f","(KMbD, KMNbc, KMNDc)."),
("h","Example"),
("p","For a = 3 and m = 3, the binary number 1001001 is 73 in decimal. Here N = 73, q = 15, b = 2, c = 1, M = 2, D = 5 and K = 1. Thus"),
("f","4/73 = 1/20 + 1/292 + 1/730."),
("h","Why the additional families matter"),
("p","The earlier Chebyshev family has odd-index values equal to 1 modulo 32. Its even-index values are 3 modulo 4. The Leonardo numbers for m = 79 + 240j, with j at least zero, are 25 modulo 32 and 1 modulo 840. This follows from the Fibonacci period modulo 1680."),
("p","The first such value, 28,944,668,049,352,441, is prime. Section 1 of the full paper gives a certificate. The argument makes no claim of infinitely many primes in this sequence.")])
]
for name,file in [('Body','open-sans/OpenSans-Regular.ttf'),('Bold','open-sans/OpenSans-Bold.ttf'),('Mono','dejavu/DejaVuSansMono.ttf')]:
    pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/'+file))
title='Erdős–Straus  /  More infinite families'
txt=title+'\n\n'+'\n\n'.join(f'{i}. {head}\n\n'+'\n\n'.join(v for _,v in blocks) for i,(head,blocks) in enumerate(pages,1))+'\n'
txt=txt.replace('×','*').replace('−','-').replace('²','^2').replace('... .','...').replace('Erdős–Straus','Erdos-Straus')
assert txt.isascii()
Path('More-families-mobile.txt').write_text(txt)
W,H=360,805
cv=Canvas('More-families-mobile.pdf',pagesize=(W,H))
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
    line(306,30,f'{i} / 7','Bold',11,teal)
    cv.setStrokeColor('#9AC8C2')
    cv.line(20,H-42,W-20,H-42)
    line(20,75,head,'Bold',20)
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
from fractions import Fraction
assert Fraction(4,73)==sum(Fraction(1,j) for j in [20,292,730])
content=subprocess.check_output(['pdftotext','-layout','More-families-mobile.pdf','-'],text=True)
for _,blocks in pages:
    for kind,v in blocks:
        if kind=='f':
            assert ''.join(v.split()) in ''.join(content.split()),v
