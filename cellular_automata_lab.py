"""Cellular automata lab."""
def elementary(rule,width=61,gens=16):
    row=[0]*width; row[width//2]=1; out=[]
    for _ in range(gens):
        out.append("".join("#" if c else "." for c in row))
        row=[(rule>>((row[i-1]<<2)|(row[i]<<1)|row[(i+1)%width]))&1 for i in range(width)]
    return out
def life_step(cells):
    from collections import Counter
    counts=Counter((x+dx,y+dy) for x,y in cells for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy)
    return {c for c,n in counts.items() if n==3 or (n==2 and c in cells)}
def demo():
    print("Rule 90:"); print("\n".join(elementary(90,gens=10)))
    glider={(1,0),(2,1),(0,2),(1,2),(2,2)}
    for gen in range(5):
        print(f"Glider gen {gen}:",sorted(glider)); glider=life_step(glider)
if __name__=="__main__": demo()
