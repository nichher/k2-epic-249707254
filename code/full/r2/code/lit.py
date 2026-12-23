"""download arXiv sources + VizieR(CfA) tables of K2 lists, look for the EPIC / position"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import subprocess,tarfile,os,re,sys,io,gzip,time
D=ROOT+'/r2/dl/lit/'
P=dict(Kruse2019='1907.10806',Zink2020_C5='2001.11515',Zink2020_III='2006.16261',Zink2021='2109.02675',CastroGonzalez2020='2007.12744',Heller2019_I='1904.00651',Heller2019_II='1905.09038',deLeon2021='2108.05621',OjOS2021='2109.03346',Christiansen2022='2203.02087',Pope2016='1606.01264',Crossfield2016='1607.05263',Crossfield2018='1806.03127',Mayo2018='1802.05277',Livingston2018a='1806.11504',Livingston2018b='1810.04074',Yu2018='1803.04091',Dressing2017='1703.07416',Dressing2019='1905.11457',HardegreeUllman2020='2001.11511',Dattilo2019='1903.10507',TFAW2022='2210.10805',EphMatch2024='2402.07903',Christiansen2023_VII='2311.18709',HU2025_VIII='2508.05734',K2C19_2023='2305.18516',Mireles_K2_2025='2502.04436',Cool2026='2601.19870')
for n,a in P.items():
    f=D+a+'.src'
    if not os.path.exists(f):
        subprocess.run(['curl','-sSL','-m','90','https://export.arxiv.org/e-print/'+a,'-o',f]); time.sleep(3)
    b=open(f,'rb').read(); txt={}
    try:
        t=tarfile.open(fileobj=io.BytesIO(b)); 
        for m in t.getmembers():
            if m.isfile() and m.size<3e7 and re.search(r'\.(tex|txt|dat|csv|tbl|mrt|tab)$',m.name,re.I): txt[m.name]=t.extractfile(m).read().decode('latin1')
    except Exception:
        try: txt['x']=gzip.decompress(b).decode('latin1')
        except Exception: txt['raw']=b.decode('latin1')[:0]
    al='\n'.join(txt.values()); ep=set(re.findall(r'\b(2\d{8})\b',al)); c15=[e for e in ep if '249000000'<=e<'250200000']; ti=re.search(r'\\title(?:\[[^\]]*\])?\{([^\n]{5,140})',al)
    camp=re.findall(r'[Cc]ampaigns?[~ ][^.]{0,40}',al)[:2]
    print('%-22s %s files %d EPICs %d in 2490-2501e5: %d  HIT %s | %s'%(n,a,len(txt),len(ep),len(c15),'249707254' in al,(ti[1] if ti else '')[:90]),camp,flush=True)
