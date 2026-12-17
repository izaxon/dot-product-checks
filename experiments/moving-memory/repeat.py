"""Additional test, chosen after the locked scan. Closed initial states only."""
from scan import advance, rule, interior, save
from audit import scatter, entries


def packed(x,offset):
    return tuple(sum(1<<(p+offset) for p,d in x if d==v) for v in (-1,1))


def unpacked(x,offset):
    result=[]
    for field,d in zip(x,(-1,1)):
        while field:
            i=field&-field
            result.append((i.bit_length()-1-offset,d))
            field^=i
    return tuple(sorted(result))


def run(value,count,gap,delay):
    # All probes start in flight from the left. Also test a delay of one step.
    start=((-3,1),(0,1),(4,-1 if value else 1))
    first=88+delay
    train=tuple((-first-j*gap,1) for j in range(count))
    end=128+delay+(count-1)*gap
    offset=first+gap*count+end+6
    fields=packed(start+train,offset)
    tables=entries('B',2)
    assert sum(map(int.bit_count,fields))==count+3
    for _ in range(end):
        fields=scatter((fields[0]>>1,fields[1]<<1),'B',tables)
    out=unpacked(fields,offset)
    assert len(out)==count+3
    if count<=16:
        x=tuple(sorted(start+train))
        gate=rule('B',2)
        for t in range(end):
            x=advance(x,gate,'B')
        assert x==out
    if not value:
        expected=[(p+end,1) for p,d in start+train]
    elif not delay:
        expected=[(-1,1),(0,1),(end,1)]+[(-42-j*gap,-1) for j in range(count)]
    else:
        expected=[(end,1),(-44-(count-1)*gap,-1),(43+(count-1)*gap,1)]
        expected.extend((40+j*gap,1) for j in range(count))
    assert tuple(sorted(expected))==out
    return dict(value=value,probes=count,spacing=gap,delay=delay,steps=end,
                left=sum(d==-1 for p,d in out),inside=len(interior(out)),total=len(out))


if __name__=='__main__':
    rows=[run(v,k,g,d) for g in (16,32,64) for k in (1,2,8,16,128)
          for v in (0,1) for d in (0,1)]
    save('repeat.csv',rows)
    print(rows[-4:])
