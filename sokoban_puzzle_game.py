# Sokoban Puzzle Game
from collections import deque
LEVEL=["#####","#@$.#","#   #","#####"]
DIRS={"U":(-1,0),"D":(1,0),"L":(0,-1),"R":(0,1)}
class Sokoban:
    def __init__(self,rows):
        self.walls=set();self.targets=set();self.boxes=set();self.player=None;self.moves=0
        self.h=len(rows);self.w=max(len(r) for r in rows)
        for y,row in enumerate(rows):
            for x,ch in enumerate(row):
                if ch=="#":self.walls.add((y,x))
                elif ch==".":self.targets.add((y,x))
                elif ch=="$":self.boxes.add((y,x))
                elif ch=="*":self.boxes.add((y,x));self.targets.add((y,x))
                elif ch=="@":self.player=(y,x)
                elif ch=="+":self.player=(y,x);self.targets.add((y,x))
    def won(self): return self.boxes==self.targets
    def move(self,d):
        dy,dx=DIRS[d];y,x=self.player;ny,nx=y+dy,x+dx
        if (ny,nx) in self.walls:return False
        if (ny,nx) in self.boxes:
            by,bx=ny+dy,nx+dx
            if (by,bx) in self.walls or (by,bx) in self.boxes:return False
            self.boxes.remove((ny,nx));self.boxes.add((by,bx))
        self.player=(ny,nx);self.moves+=1;return True
    def render(self):
        out=[]
        for y in range(self.h):
            row=""
            for x in range(self.w):
                p=(y,x)
                row+="#" if p in self.walls else "@" if p==self.player else "*" if p in self.boxes and p in self.targets else "$" if p in self.boxes else "." if p in self.targets else " "
            out.append(row)
        return "\n".join(out)
    def solve(self):
        start=(self.player,tuple(sorted(self.boxes)));q=deque([(start,"")]);seen={start}
        while q:
            (player,boxes),path=q.popleft();boxes=set(boxes)
            if boxes==self.targets:return path
            for d,(dy,dx) in DIRS.items():
                ny,nx=player[0]+dy,player[1]+dx;nb=set(boxes)
                if (ny,nx) in self.walls:continue
                if (ny,nx) in nb:
                    by,bx=ny+dy,nx+dx
                    if (by,bx) in self.walls or (by,bx) in nb:continue
                    nb.remove((ny,nx));nb.add((by,bx))
                state=((ny,nx),tuple(sorted(nb)))
                if state not in seen:seen.add(state);q.append((state,path+d))
        return None
if __name__=="__main__":
    g=Sokoban(LEVEL);print(g.render());sol=g.solve();print("Solution:",sol)
    for m in sol:g.move(m)
    print(g.render());print("Won:",g.won(),"Moves:",g.moves)
