"""Typeset the research note. Run after analysis.py. See README.md."""
import pymupdf as pdf
from pathlib import Path
import os, csv
from analysis import *
os.chdir(Path(__file__).parent)
doc=pdf.open()
folder=Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'
names={'R':'segoeui','B':'segoeuib','T':'georgia','G':'georgiab','M':'times'}
fonts={k:pdf.Font(fontfile=str(folder/(v+'.ttf'))) for k,v in names.items()}
def c(s):return tuple(x/255 for x in bytes.fromhex(s))
ink=c('162C43');grey=c('486175');teal=c('006E67');rust=c('B44726');pale=c('E7F4F1');fog=c('F0F4F7');line=c('D4DFE4')
def width(s,f,z): return fonts[f].text_length(s,fontsize=z)
def t(x,y,s,z=11,f='R',col=ink,align='left'):
    w=width(s,f,z)
    if align=='right':x-=w
    if align=='mid':x-=w/2
    if x+w>570 or x<26: print('overflow',len(doc),s)
    assert all(fonts[f].has_glyph(ord(k)) for k in s), (f,s)
    page.insert_text((x,y),s,fontname=f,fontsize=z,color=col)
def rect(x,y,w,h,col):
    page.draw_rect((x,y,x+w,y+h),color=None,fill=col)
def rule(x,y,u,v,col=line,l=.7):
    page.draw_line((x,y),(u,v),color=col,width=l)
def para(y,s,z=11.3,w=495,x=50,col=ink,step=16.6,f='R'):
    row=''
    for a in s.split():
        if width((row+' '+a).strip(),f,z)>w:
            t(x,y,row,z,f,col);row='';y+=step
        row=(row+' '+a).strip()
    t(x,y,row,z,f,col)
    if y>780:print('overlong',len(doc),y)
    return y+step
def new(tag,title):
    global page
    page=doc.new_page(width=595,height=842)
    for k in fonts:page.insert_font(fontname=k,fontbuffer=fonts[k].buffer)
    t(50,43,'YUKAWA LAB     /     RESEARCH NOTE',9,'B',teal)
    t(545,43,tag.upper(),9,'B',grey,'right');rule(50,56,545,56)
    rule(50,793,545,793);t(50,812,'Soumen Basak    /    Independent research                                       Revision 2   ·   December 2026',8.6,'R',grey)
    t(545,812,'%02d   /   07'%len(doc),9,'B',teal,'right')
    if title:t(50,102,title,23,'T')
def head(y,s):t(50,y,s,14,'B',teal)
def eq(y,s):
    rect(50,y-21,495,32,fog);t(297,y,s,13.7,'M',ink,'mid')
def table(y,cols,rows,step=27,z=10.4):
    for i,row in enumerate(rows):
        rect(50,y,495,step,ink if not i else fog if i%2 else (1,1,1))
        for j,(x,v) in enumerate(zip(cols,row)):
            assert width(v,'B' if not i else 'R',z)<(cols+[555])[j+1]-x-4,v
            t(x,y+step*.5+3.6,v,z,'B' if not i else 'R',(1,1,1) if not i else ink)
        y+=step
    rule(50,y,545,y);return y
def note(y,title,s,h=83):
    rect(50,y,495,h,pale);rect(50,y,3,h,teal)
    t(64,y+21,title,11,'B',teal)
    end=para(y+40,s,10.7,465,64,ink,15)
    assert end<y+h+6,(len(doc),end,y+h)
new('01    /    Abstract','')
t(50,111,'Where does the electron sit',31,'T')
t(50,150,'in a scan of Yukawa couplings?',31,'T')
t(50,184,'Soumen Basak    ·    Independent research    ·    Working paper for review',11,'B',teal)
para(220,'Does the observed electron mass sit near an upper limit for chemistry? We revisit the proposed bounds by varying the electron Yukawa coupling and electromagnetic strength while holding nuclear masses and the Higgs scale fixed. We ask a narrower question that the model can answer. What fraction of the selected parameter space has a lighter electron?')
head(321,'The answer changes with the measure')
para(346,'We compare two upper limits. One keeps the proton–proton reaction exothermic at rest. The other excludes spontaneous capture of a free electron by a proton at rest. Both impose a 0.1 eV minimum hydrogen binding energy. Neither criterion establishes habitability.')
t(50,427,'FIGURE 1     /     Percentile of the observed electron mass',10,'B',grey)
x0=204;sc=3.34
for i in [0,25,50,75,100]:
    x=x0+i*sc;rule(x,456,x,577,grey if i==50 else line)
    t(x,450,str(i)+'%',9,'R',grey,'mid')
for y,u,label in [(480,A,'Exothermic pp'),(548,C,'No free capture')]:
    t(50,y+4,label,11,'B')
    for j,color in enumerate([teal,rust]):
        a=rank(.1,u,j)*100
        rect(x0,y-14+19*j,a*sc,13,color)
        t(x0+a*sc+5,y-4+19*j,f'{a:.1f}',9,'B',color)
for x,s,k in [(204,'Equal log intervals',teal),(375,'Equal linear intervals',rust)]:
    rect(x,591,9,9,k);t(x+15,600,s,9.7,'B',k)
para(629,'The darker vertical line marks the median. Electromagnetic strength spans 0.2 to 2 times its observed value with equal weight per log interval. The colors distinguish the two ways of weighting electron masses.',10.1,col=grey,step=14)
note(679,'Main result','For the free-capture limit, changing the electron weighting moves the observed value from above to below the median. This reversal survives any weighting of electromagnetic strength on the stated interval. It does not imply a probability for life or a new law of physics.',94)
new('02    /    Nuclear physics','Two thresholds for three reactions')
para(138,'Use natural units and write m for the variable electron mass in MeV. Let P, N and D be the proton, neutron and deuteron nuclear masses. Define A = 2P − D and C = N − P. Ignore neutrino masses and use free reactants with zero initial kinetic energy [1, 3].')
eq(213,'A = 0.931234 MeV                 C = 1.293333 MeV')
table(246,[60,262,346,444],[['Reaction','Q (MeV)','At m = M','At m = 1.10'],['pp     p + p → d + e⁺ + νₑ','A − m','+0.4202','−0.1688'],['pep   p + e⁻ + p → d + νₑ','A + m','+1.4422','+2.0312'],['Capture   p + e⁻ → n + νₑ','m − C','−0.7823','−0.1933']],28)
para(380,'M is the observed electron mass. A positive Q means that the reaction releases energy. The pp entry excludes subsequent positron annihilation. Neither Q nor its sign gives a stellar reaction rate.',10.4,col=grey,step=15)
head(446,'A counterexample to the proposed hard limit')
para(472,'Throughout A < m < C, the pp reaction needs kinetic energy, the pep channel releases energy and free capture is endothermic. The interval is 0.36210 MeV wide. At 1.10 MeV, for example, a calculation that removes every point with negative pp Q would also remove an energetically open route to deuterium.')
para(557,'Barnes and Lewis [3, §5 and Fig. 5] already varied the electron mass and nuclear energy difference in stellar models. Their results rule out treating the pp sign change as a universal shutdown criterion. Borexino measured evidence for solar pep neutrinos [4]. That observation constrains our Sun alone.')
head(649,'Conversion to the electron Yukawa coupling')
para(675,'At tree level we use yₑ = √2 m / v with v = 246,000 MeV. This gives 2.938 × 10⁻⁶ at M, 5.354 × 10⁻⁶ at A and 7.435 × 10⁻⁶ at C. The pp threshold is 1.82 times the observed mass. Free capture starts at 1.39 times the pp threshold. Atomic binding shifts the threshold for bound hydrogen. We use only free particles here.')
new('03    /    Geometry','Which quantities can vary independently?')
head(143,'The fixed-mass model has two coordinates')
para(169,'Write r = α / α₀, x = ln r and y = ln(m / M). Holding v fixed makes y the log change in the electron Yukawa coupling. The proton-to-electron mass ratio supplies no additional coordinate when P is fixed.')
eq(242,'z = ln[(P / m) / (P / M)] = −y')
para(278,'The allowed points lie on a sheet in (x, y, z) with zero three-dimensional volume. We integrate in dx dy. An area measured on the embedded sheet would differ by a constant factor of √2, which cancels in ranks. If P and v vary, z gains the term ln(P/P₀) − ln(v/v₀) relative to minus the log Yukawa change. That extension needs a joint model for nuclear masses.')
head(391,'A binding-energy cut couples the two coordinates')
para(417,'The leading nonrelativistic hydrogen binding energy uses the reduced mass. With masses in MeV and the result in eV, the condition H ≥ E gives the lower limit L on m shown below.')
eq(477,'H(m,r) = 500000 (α₀ r)² Pm / (P + m)       ·       L(r) = k / (1 − k / P)')
para(514,'Here k = E / [500000 (α₀ r)²]. If k ≥ P the interval is empty. At E = 0.1 eV the minimum mass varies by a factor of about 100 across the scan. A single rectangular lower boundary misses this dependence.')
table(575,[62,195,368],[['r','Minimum mass (MeV)','Minimum yₑ'],*[ [str(r),f'{floor(.1,r):.7f}',f'{yuk(floor(.1,r)):.4e}'] for r in [.2,1,2]]],25)
para(701,'The cut is an adjustable energy scale. A radiation field also has a spectrum, intensity and exposure time. Shielding and recombination affect ionization. We therefore treat both 0.1 eV and the original 0.00023 eV thermal scale as scenarios. The α interval is a scan choice, with no claim about galaxy formation or nuclear stability.')
new('04    /    Analytical result','When must the ranking reverse?')
para(140,'Let U be the upper mass limit, either A or C. At each r, select L(r) ≤ m ≤ U. A rank F is the fraction of selected weight with m ≤ M. First calculate the conditional rank at a single r where L < M < U. Write L for L(r).')
eq(215,'F(log) = ln(M / L) / ln(U / L)                 F(linear) = (M − L) / (U − L)')
head(266,'Proposition')
para(292,'For a positive cutoff, if 2M < U < M² / L at every r, the observed mass lies above the log-uniform median and below the linear-uniform median for any nonzero finite weighting of r. The same statement holds for a varying U(r) satisfying these inequalities pointwise.')
head(369,'Proof')
para(396,'The log-uniform median is √(LU). It falls below M when LU < M². The linear median is (L + U) / 2. It exceeds M whenever U > 2M, since L is positive. Each full rank is a weighted average of its slice ranks, using the selected slice weight under that measure. If all slices lie on the same side of one half, so does their average. This proves the claim.')
para(489,'For E = 0.1 eV the largest L occurs at r = 0.2. Substitution gives the sufficient interval below. Its endpoints are rounded for display.')
eq(543,'1.0220 MeV < U < 2.7807 MeV')
para(581,'The free-capture threshold C lies inside this interval. With U = C, the smallest log rank occurs at the largest L. The linear rank never exceeds M / C. Consequently, even a weighting concentrated at one value of r cannot remove the reversal.')
note(644,'Bounds for every weighting of r on [0.2, 2]','With the 0.1 eV cut and fixed C, the log rank is at least 64.59% and the linear rank is below 39.52%. These inequalities require the specified mass weights within each slice. They do not extend to arbitrary correlations between the electron mass and other physical inputs.',92)
para(758,'The pp limit A falls below 2M. The proposition makes no prediction for that case.',10.3,col=grey)
new('05    /    Sensitivity','How much do the assumptions matter?')
para(138,'To interpolate between the two measures, give each dx dy element weight exp(p y). At p = 0, equal mass ratios get equal weight. At p = 1, equal mass differences get equal weight. We integrate the whole selected region before normalizing [5, 6].')
t(50,209,'FIGURE 2     /     Observed percentile as the electron weighting changes',10,'B',grey)
X=lambda p:88+p*282
Y=lambda q:404-(q-.2)*225
for q in [.2,.35,.5,.65,.8,.95]:
    rule(88,Y(q),511,Y(q),grey if q==.5 else line)
    t(80,Y(q)+3,f'{q*100:.0f}%',9,'R',grey,'right')
for a in [0,.25,.5,.75,1,1.25,1.5]:
    t(X(a),422,f'{a:g}',9,'R',grey,'mid')
for u,color in [(A,teal),(C,rust)]:
    pts=[(X(j/100),Y(rank(.1,u,j/100))) for j in range(151)]
    page.draw_polyline(pts,color=color,width=2.1)
    a=root(lambda p:rank(.1,u,p)-.5,0,2)
    page.draw_circle((X(a),Y(.5)),3,color=color,fill=color)
    t(X(a)+6,Y(.5)-7,f'{a:.3f}',9,'B',color)
t(50,448,'pp limit',10,'B',teal);t(116,448,'Free-capture limit',10,'B',rust);t(545,448,'Exponent p     /     0.1 eV cut',10,'R',grey,'right')
para(476,'Between p = 0.696 and 1.131 (rounded), switching the upper limit alone moves the observed mass across the median. At fixed selection, increasing p favors heavier masses. This makes each rank decrease continuously.',10.6,step=15)
table(531,[59,146,242,342,442],[['Cut (eV)','pp · log','pp · linear','Capture · log','Capture · linear'],*[[str(E)]+[f'{100*rank(E,u,p):.2f}%' for u in [A,C] for p in (0,1)] for E in [.00023,.1,1,10]]],25,10)
para(683,'The pp linear rank crosses 50% at E = 0.44956 eV for r from 0.2 to 2. Narrowing the range to 0.5–1.5 moves that crossing to 1.49322 eV. At 10 eV even the log rank for capture falls below half. The reversal has a defined range of validity. None of the ranks is a p-value or a probability of observers.')
new('06    /    Reproducibility','Numerical checks and corrections')
head(144,'How to reproduce the ranks')
para(169,'For each x, integrate exp(p y) from ln(L/M) to ln(u/M). The result is ln(u/L) for p = 0 and [(u/M)ᵖ − (L/M)ᵖ] / p otherwise. Empty slices contribute zero. Integrate over x to get W(u). The rank is W(M) / W(U). At 0.1 eV the log areas W(A) and W(C) are 10.58476 and 11.34109 in dx dy.')
para(258,'The supplied code uses 1,024 Simpson panels after clipping the interval. For linear weighting it also evaluates the exact mass integral J(u) = M W(u). Set B = E / (500000 α₀²), a = max(r_min, √[B(1/u + 1/P)]) and b = r_max. For a < b, integration gives')
eq(326,'J(u) = u ln(b/a) − (P/2) ln[(1 − B/(Pb²)) / (1 − B/(Pa²))]')
para(360,'Across seven cutoffs and two caps, both the difference from the exact linear ranks and the rank change on doubling the panels were below 2 × 10⁻¹³. This checks numerical implementation. It cannot validate the chosen physical model.',10.7,step=15.4)
head(430,'What changed from the original manuscript [7]')
table(450,[59,225,380],[['Quantity','Original','Recalculated'],['Lower log coordinate','−5.67 in §3.6','−4.97673'],['Log width in y','6.28','5.58912'],['Box volume','≈148','131.661'],['Yukawa midpoint','2.3 or 2.4 × 10⁻⁷','3.2711 × 10⁻⁷']],25)
para(601,'For this audit alone use the paper’s rounded reference 2.9 × 10⁻⁶, endpoints 2 × 10⁻⁸ and 5.35 × 10⁻⁶, ratios 137 to 3.8 million and r from 0.2 to 2. The printed −5.67 corresponds to about 10⁻⁸. Multiplying the three consistent log widths gives 131.661. The midpoint is the square root of the endpoint product.')
para(697,'This reconstruction explains the arithmetic only. The old box counts dependent variables independently in the fixed-mass case. A uniform log density has no unique most probable point. The original “progress ceiling” and claims about technological speed have no predictive model and are omitted.')
new('07    /    Evidence','Evidence, limits and next tests')
head(142,'Reference values and external checks')
para(166,'CODATA 2022 [1] gives M = 0.51099895069, P = 938.27208943, N = 939.56542194 and D = 1875.61294500 in MeV, with α₀ = 0.0072973525643. The leading formula gives H(M,1) = 13.598287 eV versus 13.598433 eV in the NIST handbook [2]. The small residual is consistent in scale with the limited precision expected of the leading model. We do not fit the cutoff to this datum.',10.9,step=15.5)
head(269,'Scope of the result')
para(294,'The rank reversal is a property of a specified selection rule. It shows why an observer’s position in the original box cannot, by itself, reject a flat log prior. The thresholds and the study of varying electron masses have precedents [3, 5, 6]. Priority for this particular diagnostic has not been established.',10.9,step=15.5)
para(368,'A physical extension would vary the neutron–proton splitting and deuteron binding with α and quark masses, recalculate stellar rates, opacity and lifetimes, and test the selection against those outputs. A model that violates the inequalities on page 4 requires a fresh integration. The present scan holds nuclear masses fixed even as α varies.',10.9,step=15.5)
head(459,'References and provenance')
refs=[
('NIST. 2022 CODATA recommended values of the fundamental physical constants.','https://physics.nist.gov/cuu/Constants/Table/allascii.txt'),
('NIST. Handbook of Basic Atomic Spectroscopic Data, Hydrogen, Table 1.','https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm'),
('Barnes & Lewis (2017). Producing the deuteron in stars. JCAP 07, 036. §5, Fig. 5.','https://arxiv.org/abs/1703.07161'),
('Borexino Collaboration (2012). First evidence of pep solar neutrinos. PRL 108, 051302.','https://arxiv.org/abs/1110.3230'),
('Donoghue, Dutta & Ross (2006). Quark and lepton masses and mixing in the landscape.','https://arxiv.org/abs/hep-ph/0511219'),
('Sandora (2019). Multiverse predictions for habitability. The number of stars and their properties.','https://arxiv.org/abs/1901.04614'),
('Basak & Deepseek. Reasearch Doc.pdf, supplied 11-page manuscript, §§3–7 and App. A–B.','')]
for i,(s,url) in enumerate(refs):
    y=484+i*27
    t(50,y,'[%d]'%(i+1),9.6,'B',grey)
    t(73,y,s,9.7,'R',teal if url else ink)
    if url:page.insert_link({'kind':pdf.LINK_URI,'from':pdf.Rect(73,y-11,540,y+3),'uri':url})
rule(50,671,545,671)
para(694,'Revision disclosure. The original manuscript credits Soumen Basak and Deepseek. ChatGPT assisted with literature review, derivations, code, verification and writing. Two additional AI reviews checked nuclear physics and geometry. This draft awaits human author approval and independent scientific review. The companion package contains the calculation, tables and source.',10.1,col=grey,step=14.5)
doc.set_metadata({'title':'Where does the electron sit in a scan of Yukawa couplings?','author':'Soumen Basak','subject':'Conditional ranks in a two-parameter model | Working paper'})
doc.set_toc([[1,s,i+1] for i,s in enumerate(['Abstract','Nuclear thresholds','Geometry','Rank reversal proof','Sensitivity','Numerical checks','Evidence and sources'])])
doc.subset_fonts()
doc.save('Yukawa-Revision.pdf',garbage=4,deflate=True)
