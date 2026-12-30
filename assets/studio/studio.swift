import AppKit
import SceneKit
import Metal
import simd
let out=CommandLine.arguments[1]
let mode=CommandLine.arguments.count>2 ? CommandLine.arguments[2] : "all"
let navy=NSColor(srgbRed:0.043,green:0.067,blue:0.125,alpha:1)
let cobalt=NSColor(srgbRed:0.231,green:0.51,blue:0.965,alpha:1)
let ice=NSColor(srgbRed:0.62,green:0.83,blue:1,alpha:1)
let copper=NSColor(srgbRed:0.133,green:0.827,blue:0.933,alpha:1)
let pearl=NSColor(srgbRed:0.886,green:0.910,blue:0.941,alpha:1)
let graphite=NSColor(srgbRed:0.18,green:0.23,blue:0.3,alpha:1)
let mint=NSColor(srgbRed:0.49,green:0.65,blue:0.97,alpha:1)
func mat(_ color:NSColor,_ metal:Double=0.25,_ rough:Double=0.35,_ emit:Bool=false)->SCNMaterial {
    let m=SCNMaterial();m.lightingModel = .physicallyBased;m.diffuse.contents=color;m.metalness.contents=metal;m.roughness.contents=rough
    if emit {m.emission.contents=color;m.emission.intensity=0.6}
    return m
}
func box(_ parent:SCNNode,_ x:CGFloat,_ y:CGFloat,_ z:CGFloat,_ w:CGFloat,_ h:CGFloat,_ depth:CGFloat,_ color:NSColor,_ radius:CGFloat=0.06,_ metal:Double=0.25,_ emission:Bool=false)->SCNNode{
    let g=SCNBox(width:w,height:h,length:depth,chamferRadius:radius);g.materials=[mat(color,metal,0.34,emission)]
    let n=SCNNode(geometry:g);n.position=SCNVector3(x,y,z);parent.addChildNode(n);return n
}
func sphere(_ parent:SCNNode,_ x:CGFloat,_ y:CGFloat,_ z:CGFloat,_ r:CGFloat,_ color:NSColor,_ metal:Double=0.3,_ emit:Bool=false)->SCNNode {
    let g=SCNSphere(radius:r);g.segmentCount=36;g.materials=[mat(color,metal,0.23,emit)];let n=SCNNode(geometry:g);n.position=SCNVector3(x,y,z);parent.addChildNode(n);return n
}
func ring(_ parent:SCNNode,_ x:CGFloat,_ y:CGFloat,_ z:CGFloat,_ r:CGFloat,_ tube:CGFloat,_ color:NSColor,_ a:CGFloat,_ b:CGFloat,_ c:CGFloat)->SCNNode {
    let g=SCNTorus(ringRadius:r,pipeRadius:tube);g.ringSegmentCount=96;g.pipeSegmentCount=20;g.materials=[mat(color,0.62,0.26)];let n=SCNNode(geometry:g);n.eulerAngles=SCNVector3(a,b,c);n.position=SCNVector3(x,y,z);parent.addChildNode(n);return n
}
func bar(_ p:SCNNode,_ a:SCNVector3,_ b:SCNVector3,_ r:CGFloat,_ c:NSColor)->SCNNode{
    let v=SIMD3<Float>(Float(b.x-a.x),Float(b.y-a.y),Float(b.z-a.z))
    let len=simd_length(v);let g=SCNCylinder(radius:r,height:CGFloat(len));g.materials=[mat(c,0.62,0.25)]
    let n=SCNNode(geometry:g);n.simdPosition=SIMD3<Float>(Float((a.x+b.x)/2),Float((a.y+b.y)/2),Float((a.z+b.z)/2));n.simdOrientation=simd_quatf(from:SIMD3<Float>(0,1,0),to:simd_normalize(v));p.addChildNode(n);return n
}
func lamp(_ scene:SCNScene,_ pos:SCNVector3,_ color:NSColor,_ power:CGFloat,_ ambient:Bool=false){
    let n=SCNNode();n.light=SCNLight();n.light!.type=ambient ? .ambient : .omni;n.light!.color=color;n.light!.intensity=power;n.position=pos;scene.rootNode.addChildNode(n)
}
func stage(_ root:SCNNode,_ size:CGFloat=4.1){
    _=box(root,0,-0.63,0,size,0.31,size,graphite,0.16,0.45)
    _=box(root,0,-0.43,0,size-0.1,0.12,size-0.1,navy,0.08,0.55)
    _=box(root,0,-0.55,CGFloat(size/2)-0.06,size-0.35,0.022,0.02,ice,0.005,0,true)
    for i in 0..<8 { _=box(root,CGFloat(i)*0.22-0.77,-0.38,CGFloat(size/2)-0.28,0.13,0.02,0.05, i%3 == 0 ? copper : ice,0.008,0,true) }
}
func setup(_ card:Bool)->(SCNScene,SCNNode,SCNRenderer){
    let s=SCNScene();s.background.contents=navy
    let root=SCNNode();s.rootNode.addChildNode(root)
    let cam=SCNNode();cam.camera=SCNCamera();cam.camera!.usesOrthographicProjection=true;cam.camera!.orthographicScale=card ? 3.9 : 4.4
    cam.position=SCNVector3(6.8,4.9,8.8);cam.look(at:SCNVector3(0,0.8,0));s.rootNode.addChildNode(cam)
    lamp(s,SCNVector3(-4,7,5),pearl,1350)
    lamp(s,SCNVector3(5,3,-5),ice,1800)
    lamp(s,SCNVector3(-2,0,5),copper,480)
    lamp(s,SCNVector3Zero,NSColor(white:0.95,alpha:1),260,true)
    let renderer=SCNRenderer(device: MTLCreateSystemDefaultDevice(),options:nil);renderer.scene=s;renderer.pointOfView=cam
    return(s,root,renderer)
}
func save(_ renderer:SCNRenderer,_ name:String,_ i:Int,_ dims:Int) {
    let img=renderer.snapshot(atTime:Double(i)/24,with:CGSize(width:dims,height:dims),antialiasingMode:.multisampling4X)
    let data=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
    try! data.write(to:URL(fileURLWithPath:"\(out)/\(name)-\(String(format:"%03d",i)).png"))
}
func hero(){
    let (_,root,renderer)=setup(false);stage(root,4.8)
    // Detailed workstation: a suspended compute core inside a precision-machined cage.
    let core=SCNNode();root.addChildNode(core);core.position.y=1.24
    _=box(core,0,0,0,1.65,1.65,1.65,cobalt,0.17,0.65)
    // six inset chip faces, fine machined fins
    for i in 0..<7 {
        _=box(core,CGFloat(i-3)*0.20,0.04,0.84,0.065,1.12,0.045,ice,0.009,0.6)
        _=box(core,0.84,0.04,CGFloat(i-3)*0.20,0.045,1.12,0.065,ice,0.009,0.6)
        _=box(core,CGFloat(i-3)*0.20,0.84,0,0.065,0.044,1.12,pearl,0.008,0.5)
    }
    _=box(core,0,0.88,0,0.65,0.075,0.65,copper,0.05,0.5,true)
    let r1=ring(root,0,1.24,0,1.66,0.075,copper,0.92,0,0.15)
    let r2=ring(root,0,1.24,0,1.83,0.055,ice,0.15,0.48,1.05)
    let r3=ring(root,0,1.24,0,2.02,0.025,graphite,1.1,0.4,-0.55)
    for i in 0..<4 {
        let a=CGFloat(i)*CGFloat.pi/2+0.3
        let x=cos(a)*1.85,z=sin(a)*1.85
        _=box(root,x,-0.04,z,0.55,0.6,0.55,graphite,0.08,0.55)
        _=box(root,x,0.28,z,0.31,0.05,0.31, i%2==0 ? copper:ice,0.02,0,true)
        _=bar(root,SCNVector3(x,0.22,z),SCNVector3(x*0.54,0.25,z*0.54),0.025,ice)
    }
    let sat=sphere(root,0,1.2,0,0.12,pearl,0.2,true)
    let sat2=sphere(root,0,1.2,0,0.10,ice,0.15,true)
    for i in 0..<72 {
        let t=CGFloat(i)*2*CGFloat.pi/72
        core.eulerAngles=SCNVector3(0.13*sin(t),0.17+0.31*sin(t),0.07*sin(t))
        core.position.y=1.24+0.11*sin(t)
        r1.eulerAngles=SCNVector3(0.92+0.12*sin(t),0.13*sin(t),0.15)
        r2.eulerAngles=SCNVector3(0.15,0.48+0.16*cos(t),1.05)
        r3.eulerAngles=SCNVector3(1.1,0.4+0.2*sin(t),-0.55)
        sat.position=SCNVector3(1.75*cos(t),1.24+0.9*sin(t),1.3*sin(t))
        sat2.position=SCNVector3(1.1*cos(t+2),1.24+1.35*sin(t+2),1.15*cos(t+2))
        save(renderer,"hero",i,560)
    }
    print("hero rendered")
}
func project(_ kind:Int,_ name:String){
    let (_,root,renderer)=setup(true);stage(root)
    let moving=SCNNode();moving.position=SCNVector3(0,0.25,0);root.addChildNode(moving)
    var osc:[SCNNode]=[]
    switch kind {
    case 0: // CRM: connected stages and quotation.
        for i in 0..<3 {
            let x=CGFloat(i-1)*1.10;let y:CGFloat=0.08+CGFloat(i)*0.28
            let item=box(moving,x,y+0.55,0,0.82,1.1,0.20,[cobalt,mint,copper][i],0.1,0.55)
            for j in 0..<4 {_=box(moving,x,y+0.23+CGFloat(j)*0.19,0.125,0.54,0.055,0.025,pearl,0.015,0.15)}
            _=box(moving,x,y-0.04,0,0.9,0.16,0.6,graphite,0.04,0.6)
            osc.append(item)
        }
        _=bar(moving,SCNVector3(-1.1,0.18,0.62),SCNVector3(1.1,0.74,0.62),0.05,ice)
        let dot=sphere(moving,-1.1,0.18,0.62,0.10,copper,0,true);osc=[dot]
    case 1: // school: three connected portals.
        _=sphere(moving,0,0.95,0,0.6,cobalt,0.45)
        for i in 0..<3{
            let a=CGFloat(i)*2*CGFloat.pi/3.0
            let x=1.35*cos(a),z=1.35*sin(a)
            _=sphere(moving,x,0.52,z,0.32,pearl,0.25)
            _=bar(moving,SCNVector3(x,0.52,z),SCNVector3(0,0.95,0),0.045,ice)
        }
        osc=[ring(moving,0,0.95,0,0.82,0.045,copper,0.6,0.1,0.7)]
    case 2: // grocery: actual crates stacked on shelves.
        for i in 0..<3{
            let x=CGFloat(i-1)*1.03
            for j in 0..<2{
                let y=CGFloat(j)*0.64+0.10
                _=box(moving,x,y,0,0.88,0.53,0.80,[cobalt,mint,copper][i],0.045,0.25)
                _=box(moving,x,y,0.41,0.65,0.25,0.025,pearl,0.020,0.05)
                for k in 0..<5{_=box(moving,x+CGFloat(k-2)*0.11,y,0.43,0.036,0.18,0.01,graphite,0.002,0)}
            }
        }
        osc=[sphere(moving,0,1.55,0.2,0.18,mint,0.2,true)]
    case 3: // wellness: orbital breathing loop.
        let ball=sphere(moving,0,1.0,0,0.7,cobalt,0.35)
        _=ring(moving,0,1,0,1.09,0.10,mint,0.25,0,0.65)
        _=ring(moving,0,1,0,1.36,0.05,ice,0.85,0.35,-0.41)
        osc=[ball]
    case 4: // expiry tracking: smart calendar and clock face.
        let face=SCNCylinder(radius:1.15,height:0.25);face.materials=[mat(pearl,0.18,0.25)]
        let f=SCNNode(geometry:face);f.position=SCNVector3(0,1,0);f.eulerAngles.x=CGFloat.pi/2;moving.addChildNode(f)
        _=ring(moving,0,1,0.14,1.06,0.065,copper,CGFloat.pi/2,0,0)
        for j in 0..<12{
            let a=CGFloat(j)*CGFloat.pi/6
            let n=box(moving,0.86*sin(a),1+0.86*cos(a),0.165,0.04,0.12,0.033,graphite,0.01)
            n.eulerAngles.z = -a
        }
        let clock=SCNNode();clock.position=SCNVector3(0,1,0.19);moving.addChildNode(clock)
        _=box(clock,0,0.36,0,0.05,0.72,0.05,cobalt,0.02)
        _=box(moving,-0.17,1.07,0.20,0.35,0.055,0.05,graphite,0.02)
        osc=[clock]
    default: // resume: structured document layers and a PDF export.
        for i in 0..<3 {
            let x=CGFloat(i-1)*0.36,z=CGFloat(i)*0.19-0.20
            _=box(moving,x,1,z,1.52,2,0.09, i==2 ? pearl:graphite,0.06,0.13)
        }
        _=box(moving,0.12,1.68,0.27,0.74,0.12,0.03,cobalt,0.02)
        for j in 0..<6 {_=box(moving,0.28,1.37-CGFloat(j)*0.18,0.27,0.97-CGFloat(j%3)*0.12,0.05,0.02,graphite,0.01)}
        osc=[box(moving,0.90,0.35,0.42,0.61,0.37,0.075,copper,0.045,0.3,true)]
    }
    for i in 0..<40 {
        let t=CGFloat(i)*2*CGFloat.pi/40
        moving.eulerAngles.y = 0.11*sin(t)
        if let n=osc.first {
            switch kind{
            case 0:n.position=SCNVector3(-1.1+1.1*(1-cos(t)),0.18+0.28*(1-cos(t)),0.62)
            case 1:n.eulerAngles.z=0.7+0.25*sin(t)
            case 2:n.position.y=1.55+0.15*sin(t)
            case 3:let sc=1+0.12*sin(t);n.scale=SCNVector3(sc,sc,sc)
            case 4:n.eulerAngles.z = -t
            default:n.position.y=0.35+0.07*sin(t)
            }
        }
        save(renderer,name,i,390)
    }
    print("\(name) rendered")
}
if mode=="hero" || mode=="all"{hero()}
if mode=="cards" || mode=="all"{for (i,n) in ["vyron","oakridge","grocery","solitude","freshkeep","resume"].enumerated(){project(i,n)}}
