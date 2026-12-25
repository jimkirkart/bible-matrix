def N(ref,greek): return {"ref":ref,"greek":greek}
def F(far_ref,far_text,text,lxx_file=None):
    d={"far_ref":far_ref,"far_text":far_text,"text":text}
    if lxx_file: d["lxx_file"]=lxx_file
    return d
UND="not determined from the texts: the order of writing gives overlapping ranges and neither text names the other. Citation needed: a dated witness to the order of writing (none in the reference of facts)."
def R(link,action,near,far,type_,justification,reason,direction="later to earlier",**kw):
    d={"link":link,"action":action,"near":near,"far":far,"type":type_,"justification":justification,"direction":direction,"reason":reason}
    d.update(kw); return d
