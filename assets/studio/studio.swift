import AppKit
import SceneKit
import Metal
import simd
let out=CommandLine.arguments[1]
let mode=CommandLine.arguments.count>2 ? CommandLine.arguments[2] : "all"
let navy=NSColor(srgbRed:0.067,green:0.094,blue:0.153,alpha:1)
let cobalt=NSColor(srgbRed:0.204,green:0.827,blue:0.60,alpha:1)
let ice=NSColor(srgbRed:0.74,green:0.91,blue:0.88,alpha:1)
let copper=NSColor(srgbRed:0.961,green:0.780,blue:0.482,alpha:1)
let pearl=NSColor(srgbRed:0.886,green:0.910,blue:0.941,alpha:1)
let graphite=NSColor(srgbRed:0.18,green:0.23,blue:0.3,alpha:1)
let mint=NSColor(srgbRed:0.655,green:0.545,blue:0.98,alpha:1)
func mat(_ color:NSColor,_ metal:Double=0.25,_ rough:Double=0.35,_ emit:Bool=false)->SCNMaterial {
    let m=SCNMaterial();m.lightingModel = .physicallyBased;m.diffuse.contents=color;m.metalness.contents=metal;m.roughness.contents=rough
    if emit {m.emission.contents=color;m.emission.intensity=0.3}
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
    lamp(s,SCNVector3(-2,0,5),copper,310)
    lamp(s,SCNVector3Zero,NSColor(white:0.95,alpha:1),260,true)
    let renderer=SCNRenderer(device: MTLCreateSystemDefaultDevice(),options:nil);renderer.scene=s;renderer.pointOfView=cam
    return(s,root,renderer)
}
func save(_ renderer:SCNRenderer,_ name:String,_ i:Int,_ dims:Int) {
    let img=renderer.snapshot(atTime:Double(i)/24,with:CGSize(width:dims,height:dims),antialiasingMode:.multisampling4X)
    let data=NSBitmapImageRep(data:img.tiffRepresentation!)!.representation(using:.png,properties:[:])!
    try! data.write(to:URL(fileURLWithPath:"\(out)/\(name)-\(String(format:"%03d",i)).png"))
}
// Generated, conceptual screen textures: no project credentials or actual customer data.
func screenTexture(_ code: Bool, _ i: Int)->NSImage {
    let w:CGFloat=640, h:CGFloat=400
    let img=NSImage(size:NSSize(width:w,height:h))
    img.lockFocus()
    NSColor(srgbRed:0.027,green:0.046,blue:0.09,alpha:1).setFill()
    NSBezierPath(rect:NSRect(x:0,y:0,width:w,height:h)).fill()
    func rect(_ x:CGFloat,_ y:CGFloat,_ ww:CGFloat,_ hh:CGFloat,_ col:NSColor,_ radius:CGFloat=3){
        col.setFill()
        NSBezierPath(roundedRect:NSRect(x:x,y:h-y-hh,width:ww,height:hh),xRadius:radius,yRadius:radius).fill()
    }
    func text(_ x:CGFloat,_ y:CGFloat,_ value:String,_ sz:CGFloat,_ color:NSColor,_ bold:Bool=false) {
        let f=bold ? NSFont.monospacedSystemFont(ofSize:sz,weight:.semibold) : NSFont.monospacedSystemFont(ofSize:sz,weight:.regular)
        (value as NSString).draw(at:NSPoint(x:x,y:h-y-sz-3),withAttributes:[.font:f,.foregroundColor:color])
    }
    rect(0,0,w,44,graphite,0)
    for j in 0..<3{rect(CGFloat(j)*25+16,15,14,14,[copper,cobalt,pearl][j],7)}
    text(115,9,code ? "app.py  —  PYTHON" : "BUILD  /  WEB APP",21,pearl,true)
    if code {
        rect(0,45,55,355,graphite,0)
        let lines:[(String,NSColor)]=[
            ("def build_app(request):",ice),
            ("    data = validate(request)",pearl),
            ("    result = service.run(data)",pearl),
            ("    return result",mint),
            ("",pearl),
            ("# API  →  DATABASE",copper),
            ("status = \"ready\"",ice)
        ]
        let active=Int((CGFloat(i)/72)*CGFloat(lines.count))%lines.count
        for (j,line) in lines.enumerated() {
            text(17,63+CGFloat(j)*39,String(j+1),19,ice)
            if j==active{rect(59,57+CGFloat(j)*39,560,36,NSColor(srgbRed:0.08,green:0.16,blue:0.27,alpha:1),4)}
            text(68,63+CGFloat(j)*39,line.0,21,line.1)
        }
        if (i/7)%2==0 {rect(68+CGFloat(lines[active].0.count)*12.6,86+CGFloat(active)*39,13,3,copper,0)}
        rect(52,359,588,41,cobalt,0);text(67,367,"✓ API CONNECTED   •   DEV",19,pearl,true)
    } else {
        rect(18,63,604,50,graphite,6);text(35,75,"SYSTEM OVERVIEW",23,pearl,true)
        for j in 0..<3 {
            let x=18+CGFloat(j)*205
            rect(x,132,190,67,graphite,6)
            text(x+12,143,["API","DATA","AI"][j],19,ice,true)
            rect(x+12,181,166,5,[copper,cobalt,mint][j],2)
        }
        rect(18,217,604,163,graphite,8)
        for j in 0..<9{
            let v:CGFloat=[54,77,45,102,80,119,92,132,124][j]+6*sin(CGFloat(i)*2*CGFloat.pi/72+CGFloat(j))
            rect(38+CGFloat(j)*63,359-v,38,v,j%2==0 ? cobalt:copper,3)
        }
    }
    img.unlockFocus()
    return img
}
func monitor(_ parent:SCNNode,_ x:CGFloat,_ y:CGFloat,_ z:CGFloat,_ w:CGFloat,_ h:CGFloat,_ yaw:CGFloat,_ initial:NSImage)->SCNMaterial {
    let group=SCNNode();group.position=SCNVector3(x,y,z);group.eulerAngles.y=yaw;parent.addChildNode(group)
    _=box(group,0,0,0,w,h,0.17,graphite,0.075,0.72)
    let panel=SCNPlane(width:w-0.16,height:h-0.16);panel.cornerRadius=0.045
    let m=SCNMaterial();m.lightingModel = .constant; m.diffuse.contents=initial;panel.materials=[m]
    let n=SCNNode(geometry:panel);n.position=SCNVector3(0,0,0.096);group.addChildNode(n)
    _=box(group,0,-h/2-0.30,-0.035,0.15,0.55,0.16,graphite,0.035,0.70)
    _=box(group,0,-h/2-0.55,0,0.82,0.105,0.54,graphite,0.045,0.6)
    return m
}
func hero(){
    let (_,root,renderer)=setup(false)
    let camera=renderer.pointOfView!
    camera.position=SCNVector3(3.8,3.15,11.2)
    camera.camera!.orthographicScale=4.45
    camera.look(at:SCNVector3(0,0.9,0))
    stage(root,4.8)
    // Two real 3D monitors, keyboard and a connected database.
    let coding=monitor(root,-1.12,1.09,-0.51,2.56,1.72,0.035,screenTexture(true,0))
    let web=monitor(root,1.20,0.83,-0.40,1.68,1.18,-0.12,screenTexture(false,0))
    let kb=SCNNode();kb.position=SCNVector3(-0.90,-0.15,0.85);root.addChildNode(kb)
    _=box(kb,0,0,0,1.95,0.09,0.70,graphite,0.05,0.58)
    for row in 0..<4 {
        for col in 0..<12 {
            _=box(kb,CGFloat(col-5)*0.148-0.075,0.06,CGFloat(row-1)*0.147-0.074,0.116,0.035,0.113,col%6==0 ? ice:navy,0.012,0.45)
        }
    }
    _=box(root,0.36,-0.13,1.08,0.40,0.17,0.63,graphite,0.13,0.6)
    _=box(root,0.36,-0.035,1.19,0.035,0.022,0.10,copper,0.008,0,true)
    // Cylindrical data stack, API connector and animated flow.
    for j in 0..<3 {
        let g=SCNCylinder(radius:0.37,height:0.19);g.materials=[mat(j%2==0 ? cobalt:ice,0.55,0.24)]
        let n=SCNNode(geometry:g);n.position=SCNVector3(1.58,-0.20+CGFloat(j)*0.22,0.81);root.addChildNode(n)
        _=ring(root,1.58,-0.095+CGFloat(j)*0.22,0.81,0.31,0.023,copper,0,0,0)
    }
    // Connected data route: Python editor → API connector → persistence → AI → dashboard.
    // A continuous moving signal makes this explanatory rather than decorative.
    let route:[SCNVector3]=[
        SCNVector3(0.16,0.65,-0.33), // edge of code editor
        SCNVector3(0.31,0.65,-0.20),
        SCNVector3(0.31,0.10,0.14), // API connector
        SCNVector3(0.31,0.10,0.84),
        SCNVector3(1.22,0.10,0.84), // database
        SCNVector3(1.58,0.43,0.81),
        SCNVector3(2.12,0.43,0.75),
        SCNVector3(2.13,1.75,0.02),
        SCNVector3(1.74,2.18,-0.37), // neural network
        SCNVector3(1.10,2.02,-0.37),
        SCNVector3(1.10,1.48,-0.24) // dashboard
    ]
    for j in 0..<(route.count-1) {
        _=bar(root,route[j],route[j+1],0.015,j<5 ? cobalt : mint)
    }
    _=box(root,0.31,0.10,0.14,0.21,0.09,0.21,graphite,0.025,0.4)
    _=box(root,0.31,0.16,0.14,0.12,0.02,0.12,copper,0.01,0.2,true)
    let apiPulse=sphere(root,0,0,0,0.062,copper,0.1,true)
    let secondPulse=sphere(root,0,0,0,0.04,ice,0.1,true)
    // Traverse using arclength to maintain a steady visible pace.
    var lengths:[CGFloat]=[];var total:CGFloat=0
    for j in 0..<(route.count-1) {
        let a=route[j],b=route[j+1]
        let l=sqrt(pow(b.x-a.x,2)+pow(b.y-a.y,2)+pow(b.z-a.z,2))
        lengths.append(l);total += l
    }
    func pointOnRoute(_ t:CGFloat)->SCNVector3 {
        var distance=t*total
        for j in 0..<lengths.count {
            if distance<=lengths[j] || j==lengths.count-1 {
                let u=min(1,distance/lengths[j]),a=route[j],b=route[j+1]
                return SCNVector3(a.x+(b.x-a.x)*u,a.y+(b.y-a.y)*u,a.z+(b.z-a.z)*u)
            }
            distance -= lengths[j]
        }
        return route.last!
    }
    // Neural network floats beside both screens above the workstation.
    let network=SCNNode();network.position=SCNVector3(1.10,2.02,-0.37);root.addChildNode(network)
    let cols:[[SCNVector3]]=[
        [SCNVector3(-0.65,-0.16,0),SCNVector3(-0.65,0.24,0)],
        [SCNVector3(0,-0.31,0),SCNVector3(0,0.03,0),SCNVector3(0,0.37,0)],
        [SCNVector3(0.62,-0.16,0),SCNVector3(0.62,0.24,0)]
    ]
    for j in 0..<2 {for a in cols[j]{for b in cols[j+1]{_=bar(network,a,b,0.013,ice)}}}
    var nodes:[SCNNode]=[]
    for (j,col) in cols.enumerated(){for v in col{nodes.append(sphere(network,v.x,v.y,v.z,0.085,j==1 ? copper:cobalt,0.25,true))}}
    for i in 0..<72 {
        let t=CGFloat(i)*2*CGFloat.pi/72
        coding.diffuse.contents=screenTexture(true,i)
        web.diffuse.contents=screenTexture(false,i)
        let q=CGFloat(i)/72
        apiPulse.position=pointOnRoute(q)
        secondPulse.position=pointOnRoute((q+0.91).truncatingRemainder(dividingBy:1))
        network.position.y=2.02+0.065*sin(t)
        for (j,n) in nodes.enumerated(){let scale=1+0.18*sin(t+CGFloat(j)*0.9);n.scale=SCNVector3(scale,scale,scale)}
        save(renderer,"hero",i,1000)
    }
    print("Developer workstation rendered")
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
// Navigation objects use the same 3D scene and Graphite Studio palette as the hero.
func navIcon(_ kind:String) {
    let (_,root,renderer)=setup(true)
    let cam=renderer.pointOfView!;cam.camera!.orthographicScale=1.55
    cam.position=SCNVector3(2.3,1.7,7.5);cam.look(at:SCNVector3(0,0,0))
    for n in renderer.scene!.rootNode.childNodes {if let l=n.light {l.intensity *= 0.52}}
    let obj=SCNNode();root.addChildNode(obj)
    let linkedinBlue=NSColor(srgbRed:0.12,green:0.43,blue:0.74,alpha:1)
    if kind=="portfolio" {
        // Layered browser window with warm metallic trim and a real grid of UI panels.
        _=box(obj,0,0,-0.06,1.60,1.23,0.15,copper,0.085,0.58)
        _=box(obj,0,-0.03,0.044,1.47,1.08,0.04,navy,0.055,0.37)
        _=box(obj,0,0.41,0.08,1.44,0.18,0.04,graphite,0.025)
        for j in 0..<3{_=sphere(obj,-0.56+CGFloat(j)*0.13,0.41,0.12,0.042,copper,0.2,true)}
        _=box(obj,-0.43,-0.12,0.085,0.44,0.61,0.045,cobalt,0.045,0.32)
        for j in 0..<3{
            _=box(obj,0.23,0.11-CGFloat(j)*0.19,0.085,0.74-CGFloat(j)*0.11,0.085,0.035,pearl,0.016,0.12)
        }
    } else if kind=="linkedin" {
        _=box(obj,0,0,0,1.36,1.36,0.26,linkedinBlue,0.13,0.43)
        let g=SCNText(string:"in",extrusionDepth:0.06)
        g.font=NSFont.systemFont(ofSize:1,weight:.bold)
        g.chamferRadius=0.012;g.flatness=0.02
        g.materials=[mat(pearl,0.12,0.31)]
        let n=SCNNode(geometry:g)
        let (lo,hi)=g.boundingBox
        let size=(hi.x-lo.x)
        let f=1.02/max(0.1,size)
        n.scale=SCNVector3(f,f,f)
        n.position=SCNVector3(-(hi.x+lo.x)/2*f,-(hi.y+lo.y)/2*f,0.145)
        obj.addChildNode(n)
    } else{
        let a=SCNVector3(-0.38,0.55,0.02),b=SCNVector3(-0.38,-0.55,0.02),c=SCNVector3(0.45,0.40,0.02),d=SCNVector3(0.45,0.06,0.02),e=SCNVector3(-0.38,-0.25,0.02)
        _=bar(obj,a,b,0.066,ice);_=bar(obj,c,d,0.065,cobalt);_=bar(obj,d,e,0.065,cobalt)
        for point in [a,b,c] {
            _=sphere(obj,point.x,point.y,point.z,0.155,cobalt,0.52)
            _=sphere(obj,point.x,point.y,point.z+0.075,0.073,pearl,0.16,true)
        }
    }
    for i in 0..<48 {
        let t=CGFloat(i)*2*CGFloat.pi/48
        obj.eulerAngles=SCNVector3(0.06*sin(t),0.24*sin(t),0.035*sin(t))
        obj.position.y=0.065*sin(t)
        save(renderer,"nav-"+kind,i,300)
    }
    print("nav-"+kind+" rendered")
}
if mode=="hero" || mode=="all"{hero()}
if mode=="cards" || mode=="all"{for (i,n) in ["vyron","oakridge","grocery","solitude","freshkeep","resume"].enumerated(){project(i,n)}}

if mode=="navigation" {for key in ["portfolio","linkedin","repositories"] {navIcon(key)}}
