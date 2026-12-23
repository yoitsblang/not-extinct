import json,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
F=json.load(open('check/final.json',encoding='utf8')); a=len(F['plants']); s=set(F['plants']); L=set(F['lead'])-s; X=set(F['nx'])-s-L; k=[('#008300',a,f'{a} photographed alive'),('#eda100',len(L),f'{len(L)} with a museum specimen since 1990\n(to be checked)'),('#2a78d6',len(X),f'{len(X)} more that the IUCN Red List\nlists as still existing'),('#c9c8c3',848-a-len(L)-len(X),f'{848-a-len(L)-len(X)} with no sign found in these checks')]
print(k); c=[q[0] for q in k for _ in range(q[1])]; W=40; fig,ax=plt.subplots(figsize=(9,7.2),dpi=150); fig.patch.set_facecolor('white')
ax.scatter([i%W for i in range(848)],[-(i//W) for i in range(848)],s=52,c=c,edgecolors='none'); ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1,W); ax.set_ylim(-28.6,3.2)
ax.text(-.4,2.4,"848 plants marked extinct in Kew's world checklist",fontsize=17,fontweight='bold',color='#0b0b0b',va='center'); ax.text(-.4,1.1,'One dot is one species',fontsize=11,color='#52514e',va='center')
for (col,n,t),(x,y) in zip(k,[(-.1,-23.6),(20,-23.6),(-.1,-26.7),(20,-26.7)]): ax.scatter([x],[y],s=95,c=col,edgecolors='none'); ax.text(x+1.1,y,t,fontsize=12,color='#0b0b0b',va='center')
plt.savefig('release/not_extinct.png',bbox_inches='tight',pad_inches=.25)
