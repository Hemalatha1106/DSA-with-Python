import heapq
#state: row,col,direction,turns,energy
n=len(grid)
m=len(grid[0])
energy=4
mxt=5
dist=[
  [
    [[[float('inf')]*(energy+1) for _ in range(mxt)] for _ in range(5)] for _ in range(m)
  ]for _ in range(n)
]
dist[0][0][4][0][energy]=grid[0][0]
heap=[(grid[0][0],0,0,4,0,energy)]
dx=[-1,0,1,0,-2,0,2,0]
dy=[0,1,0,-1,0,2,0,-2]
while heap:
  cost,r,c,previous_d,t,energy=heapq.heappop(heap)
  for i in range(8):
    cr=r+dx[i]
    cc=c+dy[i]
    if not (0<=cr<n and 0<=cc<m):
      continue
    if previous_d==4:
      nt=0
    else:
      nt=t+(i%4!=previous_d)
    if nt>mxt:
      continue  
    if i<4:
      ne=energy-1
    else:
      ne=energy-3 
    if ne<0:
      continue   
    newd=cost+grid[cr][cc]
    if newd<dist[cr][cc][i%4][nt][ne]:
      dist[cr][cc][i%4][nt][ne]=newd
      heapq.heappush(heap,(newd,cr,cc,i%4,nt,ne))  


      
    