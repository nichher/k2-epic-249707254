// Independent evidence integrator (second code path). Own transit model, own priors re-coded from the papers, Mamajek mass-radius-flux table.
// usage: ev lc.txt seqtable.txt scen N seed M R u1 u2 depth X    scen: 0 TP 1 PTP 2 STP 3 NEB(P) 4 NEB(2P twins) 5 NTP ; prints lnZ, ESS and, for 1/2, sum(L) per q bin (200 bins)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s0,s1; static inline double U(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
#define NP 4000
int n; double T[NP],F[NP],S[NP]; int ns; double sm[400],sr[400],sg[400],st[400];
static double itp(double x,double*xx,double*yy){int i=0;if(x<=xx[0])return yy[0];if(x>=xx[ns-1])return yy[ns-1];while(xx[i+1]<x)i++;return yy[i]+(yy[i+1]-yy[i])*(x-xx[i])/(xx[i+1]-xx[i]);}
#define NR 24
static double cr[NR];
// blocked flux fraction for quadratic limb darkening, circle radius k at separation z (star radius 1); I(r)=1-u1(1-mu)-u2(1-mu)^2
static double occ(double z,double k,double u1,double u2){ if(z>=1+k)return 0; double nrm=M_PI*(1-u1/3-u2/6),lo=fabs(z-k),hi=fmin(1,z+k),s=0; if(k>z){ // full inner circle r<k-z covered
    double rr=fmin(1,k-z); double m=sqrt(fmax(0,1-rr*rr)); // integral 2 pi r I dr analytically in mu
    double a=1-u1-u2,b=u1+2*u2,c=-u2; s+=2*M_PI*(a*(1-m*m)/2+b*(1-m*m*m)/3+c*(1-m*m*m*m)/4); if(k-z>=1)return s/nrm; }
  if(hi>lo){ double h=.5*(hi-lo),c0=.5*(hi+lo); for(int i=0;i<NR;i++){ double x=cr[i],r=c0+h*x,mu=sqrt(fmax(0,1-r*r)),ca=(r*r+z*z-k*k)/(2*r*z+1e-300); if(ca>1)ca=1;if(ca<-1)ca=-1; double I=1-u1*(1-mu)-u2*(1-mu)*(1-mu); s+=2*r*acos(ca)*I*h*sqrt(1-x*x)*M_PI/NR; } }
  return s/nrm; }
#define NG 90
static double rpr(double R,double M){ // planet radius pdf (Giacalone+21): flat .5-3, R^-4 (R^-7 for M<=.45) 3-6, R^-.5 6-20
  double p=M>.45?-4:-7; if(R<.5||R>20)return 0; double c1=1,c2=pow(3,-p),c3=c2*pow(6,p+.5); double I=2.5+c2*(pow(6,p+1)-pow(3,p+1))/(p+1)+c3*(sqrt(20)-sqrt(6))/.5; return (R<3?c1:R<6?c2*pow(R,p):c3*pow(R,-.5))/I; }
static double qdraw(double qm,double g,double tw){ // q^.3 below .3, q^g above; excess twins fraction tw spread over .95-1
  double g1=g+1, A=pow(.3,.3-g); double I1=(pow(.3,1.3)-pow(qm,1.3))/1.3,I2=A*(1-pow(.3,g1))/g1; if(U()<tw)return .95+.05*U(); if(U()*(I1+I2)<I1)return pow(pow(qm,1.3)+U()*(pow(.3,1.3)-pow(qm,1.3)),1/1.3); return pow(pow(.3,g1)+U()*(1-pow(.3,g1)),1/g1); }
static double gam(double a){ double d=a<1?a+1-1./3:a-1./3,c=1/sqrt(9*d); for(;;){ double x=sqrt(-2*log(U()+1e-300))*cos(2*M_PI*U()),v=1+c*x; if(v<=0)continue; v=v*v*v; double u=U(); if(log(u+1e-300)<.5*x*x+d-d*v+d*log(v)) return a<1?d*v*pow(U()+1e-300,1/a):d*v; } }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); while(fscanf(f,"%lf %lf %lf",&T[n],&F[n],&S[n])==3)n++; fclose(f); f=fopen(v[2],"r"); while(fscanf(f,"%lf %lf %lf %lf",&sm[ns],&sr[ns],&sg[ns],&st[ns])==4)ns++; fclose(f);
  int sc=atoi(v[3]); long N=atof(v[4]); s0=1234567+atol(v[5])*99991; s1=987654321ULL^s0<<7; for(int i=0;i<50;i++)U(); double M=atof(v[6]),R=atof(v[7]),U1=atof(v[8]),U2=atof(v[9]),dep=atof(v[10]),X=atof(v[11]),P=15.50222,ex=29.4244/1440;
  for(int i=0;i<NR;i++)cr[i]=cos((2*i+1)*M_PI/(2*NR)); double tmax=0; for(int i=0;i<n;i++)if(T[i]>tmax)tmax=T[i]; double L0=0; for(int i=0;i<n;i++)L0+=pow((F[i]-1)/S[i],2);
  double*B=calloc(200,8),*lw=malloc(N*8); int*qb=malloc(N*4); double mx=-1e300; double g=sg[0];(void)g;
  for(long i=0;i<N;i++){ double Mh=M,Rh=R,fr=1,k,e,om=2*M_PI*U(),u1=U1,u2=U2,w=1,q=0,Pd=P,ks=0,R2=0; // fr = share of the aperture light that comes from the eclipsed star
    if(sc==1||sc==2){ q=qdraw(.1/M,-.95,.05); double dg=itp(q*M,sm,sg)-itp(M,sm,sg),r=pow(10,-.4*dg); if(sc==1)fr=1/(1+r); else { fr=r/(1+r); Mh=q*M; Rh=itp(Mh,sm,sr); if(Rh>R)Rh=R; double te=itp(Mh,sm,st); u1=.45+.10*(te-3500)/1700;u2=.30-.13*(te-3500)/1700; } }
    if(sc>=3){ {double a_=getenv("MLO")?atof(getenv("MLO")):.5,b_=getenv("MHI")?atof(getenv("MHI")):1.;Mh=a_+(b_-a_)*U();} Rh=itp(Mh,sm,sr)*(getenv("RSC")?atof(getenv("RSC")):1); fr=X; u1=.55;u2=.17; }
    if(sc==3||sc==4){ q=sc==4?.95+.05*U():qdraw(.1/Mh,-.5,.3); Pd=sc==4?2*P:P; R2=itp(q*Mh,sm,sr); k=R2/Rh; double r=pow(10,-.4*(itp(q*Mh,sm,sg)-itp(Mh,sm,sg))); ks=1/(1+r); e=pow(U(),1/.6); }
    else { double Re=1/109.076,R0=sqrt(dep/fr)*Rh/Re,lo=fmax(.5,.5*R0),hi=fmin(20,3.5*R0); if(lo>=hi){lw[i]=-1e300;qb[i]=0;continue;} double rp=lo+(hi-lo)*U(); w=rpr(rp,Mh)*(hi-lo); k=rp*Re/Rh; double a=gam(.867),b=gam(3.03); e=a/(a+b); }
    double Mt=(sc==3||sc==4)?Mh*(1+q):Mh,a=4.2083*cbrt(Mt*Pd*Pd)/Rh; // a/R*
    if((1+k)>a*(1-e)){lw[i]=-1e300;qb[i]=0;continue;}
    double ra=(1-e*e)/(1+e*sin(om)),cm=(1+k)/(a*ra); if(cm>1)cm=1; double ci=cm*U(); w*=cm; double b=a*ra*ci,vv=2*M_PI*a/Pd*(1+e*sin(om))/sqrt(1-e*e)*sqrt(1-ci*ci);
    double am=fr*((sc==3||sc==4)?ks:1); if(!getenv("NOCUT")){ double d0=am*occ(b,k,u1,u2); double hd=sqrt(fmax(0,(1+k)*(1+k)-b*b))/vv; // quick reject: central depth or half-duration hopeless (>9 sigma)
      if(d0<.5*dep||am*occ(b,k,u1,u2)>2.2*dep||hd<.035||hd>.16){lw[i]=-1e300;qb[i]=0;continue;} }
    double m[NG+1],G[NG+1]; double dt=(tmax+ex)/NG; for(int j=0;j<=NG;j++){double z=sqrt(b*b+pow(vv*j*dt,2)); m[j]=occ(z,k,u1,u2);} // then exposure smoothing by sampling the interpolated curve
    for(int j=0;j<=NG;j++){double s=0;for(int l=0;l<9;l++){double x=fabs(j*dt+ex*((l+.5)/9-.5))/dt;int h=(int)x;if(h>=NG){continue;}s+=m[h]+(m[h+1]-m[h])*(x-h);}G[j]=s/9;}
    double c2=0; for(int j=0;j<n;j++){double x=T[j]/dt;int h=(int)x;if(h>=NG)h=NG-1;double y=1-am*(G[h]+(G[h+1]-G[h])*(x-h));c2+=pow((F[j]-y)/S[j],2);}
    lw[i]=-.5*(c2-L0)+log(w); qb[i]=(int)(q*199.999); if(lw[i]>mx)mx=lw[i]; }
  double s=0,s2=0; for(long i=0;i<N;i++){double x=exp(lw[i]-mx);s+=x;s2+=x*x;if(sc==1||sc==2)B[qb[i]]+=x;}
  printf("{\"scen\":%d,\"lnZ\":%.5f,\"ESS\":%.0f,\"maxlnL\":%.3f",sc,log(s/N)+mx,s*s/s2,mx); if(sc==1||sc==2){printf(",\"qhist\":[");for(int i=0;i<200;i++)printf("%s%.6g",i?",":"",B[i]/s);printf("]");} printf("}\n"); }
