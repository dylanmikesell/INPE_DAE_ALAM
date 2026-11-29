#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Oct  9 17:16:33 2026

@author: alam
"""
import pywt
from numpy import *
from pylab import *
from scipy import *
from scipy.special import erf
from libwwz.wwz import *

matplotlib.rc("mathtext",fontset="cm")        #computer modern font 
matplotlib.rc("font",family="serif",size=15)

close('all')

def pdf(x):
    return exp(-x**2/2)

def cdf(x):
    return (1 + erf(x/sqrt(2)))

def skew(x,mu,sig,a):
    t=(x-mu) / sig
    return pdf(t)*cdf(a*t)

def wave_convolve(d0,d1):
	pwd=[];prd=[]
	d=0
	dt=d0[1]-d0[0]
	for imode in range (int(len(d0)/2),1,-1):
		d11=convolve(d1-d,ones((imode,))/imode,mode='same')
		d=d+d11
		pd=imode*dt
		prd.append(pd)
		pwd.append(d11)
	return (prd,pwd)

def wave_hht(d0,d1):
	from scipy.special import j0
	global time0
	pwd=[];prd=[]
	for i_mode in range (0,len(d0)):
		time0=arange(1,91,0.5)#(d0[0],d0[-1],0.5)
		if d1.max()!=0:
			vm_mn=d1[d1!=0].min();tmn=d0[where(d1==vm_mn)][0]
			vm_mx=d1[d1!=0].max();tmx=d0[where(d1==vm_mx)][0]
			tx=(tmn+tmx)/2.;tp=(len(time)/len(d0))*abs(tmn-tmx)/2;amp=abs(vm_mn-vm_mx);
			wave=amp*cos(2*pi*(time0-tmx)/tp)*skew(time0,tmx,2*tp,0)
			d1[d1==vm_mn]=0;d1[d1==vm_mx]=0;
			#if tp>=(d0[-1]-d0[0]):continue
		if d1.max()==0:
			break
		prd.append(tp);pwd.append(wave)
	return (prd,pwd)

def wave_morlet(d0,d1):
	widths = logspace(log10(1), log10(20), 20)
	wave, freqs = pywt.cwt(d1, widths, 'morl')
	prd=1/freqs;pwd=wave
	return (prd,pwd)

	
PATH='/home/alam/INPE/ADENIRAN/ANALISE/'

global time
#================================================#

data=loadtxt(PATH+'Vzp_quiet.dat')
time=data[:,0];vzp=data[:,1]

figure(1,(12,12))
subplot(211)
plot(time,vzp)
xlim(1,90)

subplot(212)
prd,pwd=wave_morlet(time,vzp)
contourf(time,prd,pwd,31, cmap='seismic', shading='gouraud',
          vmax=vzp.max(), vmin=-vzp.max())
ylim(1,20)
plot(time[0]+prd,prd,'k--')
plot(time[-1]-prd,prd,'k--')
xlim(1,90)


#================================================#

data=loadtxt(PATH+'Vzp_quiet.dat')
time=data[:,0];vzp=data[:,1]

figure(31,(12,12))
subplot(111)
plot(time,vzp,'o')

t1=time[logical_and(time>=3,time<=20)]
v1=vzp[logical_and(time>=3,time<=20)]
t2=time[logical_and(time>20,time<=40)]
v2=vzp[logical_and(time>20,time<40)]
t3=time[logical_and(time>40,time<70)]
v3=vzp[logical_and(time>40,time<70)]
t4=time[logical_and(time>=70,time<=90)]
v4=vzp[logical_and(time>=70,time<=90)]


xlim(0,90)
ylabel('m/s')
title('(A) Peak vertical drift, V$_{zp}$')
vlines(21,0,100)
vlines(40,0,100)
vlines(69,0,100)
hlines(v1.mean(),0,20,'r')
hlines(v2.mean(),20,40,'r')
hlines(v3.mean(),40,70,'r')
hlines(v4.mean(),70,90,'r')


figure(41,(12,12))
prd,pwd=wave_hht(t1,v1)

subplot(111)
for i in range (len(prd)):
	a=pwd[:][i]
	tmx=time0[where(a==a.max())][0]
	plot(tmx,prd[i],'go',markersize=int(a.max()))
	plot(time0,prd[i]+a/vzp.max(),'grey')

prd,pwd=wave_hht(t2,v2)
for i in range (len(prd)):
	a=pwd[:][i]
	tmx=time0[where(a==a.max())][0]
	plot(tmx,prd[i],'bo',markersize=int(a.max()))
	plot(time0,prd[i]+a/vzp.max(),'grey')


prd,pwd=wave_hht(t3,v3)
for i in range (len(prd)):
	a=pwd[:][i]
	tmx=time0[where(a==a.max())][0]
	plot(tmx,prd[i],'ro',markersize=int(a.max()))
	plot(time0,prd[i]+a/vzp.max(),'grey')

prd,pwd=wave_hht(t4,v4)
for i in range (len(prd)):
	a=pwd[:][i]
	tmx=time0[where(a==a.max())][0]
	plot(tmx,prd[i],'go',markersize=int(a.max()))
	plot(time0,prd[i]+a/vzp.max(),'grey')

ylim(1,25)
xlim(1,90)
xlabel('Days from 1st of January 2023')
ylabel('Periods, days')
title('(B) Hilbert-Huang spectrum')

#data=loadtxt(PATH+'Vzp.dat')
#time=data[:,0];vzp=data[:,1]
#prd,pwd=wave_morlet(time,vzp)
#contourf(time,prd,pwd,31, cmap='seismic', shading='gouraud',
#          vmax=vzp.max(), vmin=-vzp.max())
#ylim(2,15)

#%%

data=loadtxt(PATH+'Vzp_quiet.dat')
time=data[:,0];v_all=data[:,1]

prd,pwd=wave_hht(time,v_all)

figure(51,(12,12))
for i in range (len(prd)):
	a=pwd[:][i]
	tmx=time0[where(a==a.max())][0]
	if tmx>1 and tmx<=20:plot(tmx,prd[i],'go',markersize=int(a.max()))
	if tmx>20 and tmx<=40:plot(tmx,prd[i],'bo',markersize=int(a.max()))
	if tmx>40 and tmx<=60:plot(tmx,prd[i],'ro',markersize=int(a.max()))
	if tmx>70 and tmx<90:plot(tmx,prd[i],'go',markersize=int(a.max()))
	plot(time0,prd[i]+a/vzp.max(),'grey')
plot(time0[0]+prd,prd,'k--')
plot(time0[-1]-prd,prd,'k--')
xlim(1,90)
ylim(1,45)

data=loadtxt(PATH+'Vzp.dat')
time=data[:,0];vzp=data[:,1]
#prd,pwd=wave_convolve(time,vzp)
#pcolormesh(time,prd,pwd,cmap=cm.seismic,vmax=10,vmin=-10)

prd,pwd=wave_morlet(time,vzp)
# for i in range (len(prd)):
# 	a=pwd[i,:]
# 	tmx=time[where(a==a.max())][0]
# 	plot(tmx,prd[i],'bo',markersize=int(a.max()))
# 	plot(time,prd[i]+a/vzp.max(),'b')
contourf(time,prd,pwd,31, cmap='seismic', shading='gouraud',
vmax=vzp.max(), vmin=-vzp.max())
ylim(2,35)

draw()
pause(2)
#close('all')
