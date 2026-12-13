
def run(data):
    required,episodes=data["required"],data["episodes"]
    if not isinstance(required,list) or len(required)>100 or not isinstance(episodes,list) or len(episodes)>10000:
        raise ValueError("input")
    if any(not isinstance(k,str) or not k for k in required) or len(set(required))!=len(required):
        raise ValueError("channels")
    wanted=set(required)
    seen=set()
    output=[]
    for record in episodes:
        episode,counts=record["id"],record["counts"]
        if not isinstance(episode,str) or not episode or episode in seen or not isinstance(counts,dict) or len(counts)>100:
            raise ValueError("episode")
        if any(not isinstance(k,str) or not k or type(n) is not int or n<0 for k,n in counts.items()):
            raise ValueError("count")
        seen.add(episode)
        output.append(dict(id=episode,missing=sorted(wanted-counts.keys()),
                           explicit_empty=sorted(k for k in wanted&counts.keys() if counts[k]==0),
                           extra=sorted(counts.keys()-wanted)))
    return {"episodes":output}
