Q=input
L=Exception
K=isinstance
J=True
I='y'
H=int
G=str
E=print
D=False
C=len
B=None
import json as M,os
N=os.path.join(os.path.dirname(__file__),'matches.json')
def Z(score):
	B='0';A=score
	if K(A,list):D=G(A[0])if C(A)>0 else B;E=G(A[1])if C(A)>1 else B
	elif K(A,G):F=A.split(':');D=F[0].strip()if C(F)>0 else B;E=F[1].strip()if C(F)>1 else B
	else:D,E=B,B
	try:I=H(D)if D.isdigit()else 0
	except L:I=0
	try:J=H(E)if E.isdigit()else 0
	except L:J=0
	return I,J
def O(team_name,num_goals):
	D=num_goals;E=[]
	if D==0:return E
	for M in range(D):
		J=Q(f"{team_name} goal {M+1}/{D} (scorer, minute, own_goal[y/n], penalty[y/n]): ").strip()
		if not J:K,L,F,G=B,B,B,B
		else:
			A=[A.strip()for A in J.split(',')];K=A[0].strip()if C(A)>0 and A[0].strip()else B;L=H(A[1].strip())if C(A)>1 and A[1].strip()else B;F=B;G=B
			if C(A)>2:F=B if A[2].strip()==''else A[2].strip().lower()==I
			if C(A)>3:G=B if A[3].strip()==''else A[3].strip().lower()==I
		E.append({'scorer':K,'minute':L,'own_goal':F,'penalty':G})
	return E
def P(goals):
	for A in goals.values():
		for C in A:
			if any(A is B for A in C.values()):return J
	return D
def A():
	Y='utf-8';L='goals'
	with open(N,'r',encoding=Y)as G:H=M.load(G)
	R=D
	for B in H:
		A=B.get(L,{})
		if P(A):R=J;break
	S=D
	if R:a=Q('Do you want to input data for goals that have any null value? (y/n): ').strip().lower();S=a==I
	T=D
	for(g,B)in enumerate(H):
		A=B.get(L,{});U=list(A.keys())
		if C(U)==2:
			K,F=U;b=A.get(K,[])==[]and A.get(F,[])==[];c=S and P(A);V=B.get('score','');W,X=Z(V)
			if(b or c)and not(W==0 and X==0):
				d=B.get('date','')[:10];e='/'.join(d.split('-')[::-1]);f=B.get('opponent',F);E(f"\n{e} | {f} | {V}");A[K]=O(K,W);A[F]=O(F,X);B[L]=A;T=J
				with open(N,'w',encoding=Y)as G:M.dump(H,G,indent=2,ensure_ascii=D)
				E('-'*62)
	if T:E('\nUpdated matches.json with entered goal data.')
	else:E('No matches with empty goals found.')
if __name__=='__main__':A()