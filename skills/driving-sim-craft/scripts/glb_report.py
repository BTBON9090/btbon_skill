"""Report GLB 2 mesh budgets, direct wheel transforms and landmark names."""
import json, struct, sys
from pathlib import Path
for path in sys.argv[1:]:
    b=Path(path).read_bytes()
    magic,version,size,n,kind=struct.unpack_from('<4sIII4s', b)
    if (magic,version,size,kind)!=(b'glTF',2,len(b),b'JSON'):
        raise ValueError(path)
    d=json.loads(b[20:20+n])
    primitives=[p for mesh in d['meshes'] for p in mesh['primitives']]
    tris=sum(d['accessors'][p.get('indices',p['attributes']['POSITION'])]['count']//3 for p in primitives if p.get('mode',4)==4)
    print(path,len(b),'bytes',len(primitives),'primitives',tris,'unique mesh triangles',len(d.get('materials',[])),'materials',len(d.get('images',[])),'images')
    for node in d['nodes']:
        if node.get('name','').startswith(('Wheel','DriverEye','SteeringWheelPivot','CarRoot','HoodPivot')):
            print(node['name'],node.get('translation',node.get('matrix','identity')))
