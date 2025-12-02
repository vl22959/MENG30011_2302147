import numpy as np
import matplotlib.pyplot as plt

print("="*120)
print("TASK 1 - 4-NODE BILINEAR QUADRILATERAL ELEMENT")
print("Student ID: 2302147")
print("="*120)

# ==============================================================================
# GIVEN VALUES

print("\n" + "="*120)
print("INPUT PARAMETERS - LIFTING LUG PROBLEM")
print("="*120)

# MATERIAL PROPERTIES (S355JR Steel)
E = 209000              # Young's modulus (MPa)
nu = 0.3                # Poisson's ratio (dimensionless)
yield_strength = 355    # Yield strength (MPa)
UTS = 630               # Ultimate tensile strength (MPa)
thickness = 34          # Thickness (mm) - dimension 'c'

# GEOMETRY
lug_width = 21          # Width of lug body (mm) - dimension 'a'
pad_width = 15          # Additional width of pad plate (mm)
element_width = lug_width + pad_width  # Total width = a + 15 = 36 mm
element_height = 84     # Height (mm) - dimension 'b'

# LOAD INFO
vessel_mass = 12        # mass (tonne)
g = 9810                # gravitational acceleration (mm/s^2)
num_lugs = 6
safety_factor = 3

# DESIGN LOAD
total_weight = vessel_mass * g      
force_per_lug = total_weight / num_lugs     
design_force = force_per_lug * safety_factor 

print(f"\nMaterial Properties (S355JR Steel):")
print(f"  Young's Modulus (E):        {E:,.0f} MPa")
print(f"  Poisson's Ratio (nu):        {nu}")
print(f"  Yield Strength:             {yield_strength} MPa")
print(f"  Ultimate Tensile Strength:  {UTS} MPa")

print(f"\nGeometry (LUG + PAD PLATE ASSEMBLY):")
print(f"  Lug body width (a):         {lug_width} mm")
print(f"  Pad plate width:            {pad_width} mm")
print(f"  Total width:                {element_width} mm (a + 15)")
print(f"  Height (b):                 {element_height} mm")
print(f"  Thickness (c):              {thickness} mm")

print(f"\nAssembly Configuration:")
print(f"  Left side (x=0 to x={lug_width}):          Lug body (with hole)")
print(f"  Right side (x={lug_width} to x={element_width}):      Pad plate (welded to vessel)")

print(f"\nLoad Calculation:")
print(f"  Vessel mass:                {vessel_mass} tonne")
print(f"  Total weight = mass * g:    {vessel_mass} * {g} = {total_weight/1000:.1f} kN")
print(f"  Number of lugs:             {num_lugs}")
print(f"  Force per lug = total/lugs: {total_weight:.0f} / {num_lugs} = {force_per_lug/1000:.1f} kN")
print(f"  Safety factor:              {safety_factor}")
print(f"  Design force = force * SF:  {force_per_lug:.0f} * {safety_factor} = {design_force/1000:.1f} kN")

# PHYSICAL COORDINATE FOR EACH NODE (FROM GEOMETRY)
# LUG + PAD PLATE ASSEMBLY (RIGHT SIDE FIXED TO VESSEL)
nodes = np.array([
    [0, 0],                         # Node 1 (bottom-left) - FREE 
    [element_width, 0],             # Node 2 (bottom-right) - FIXED (PLATE WELDED TO VESSEL)
    [element_width, element_height], # Node 3 (top-right) - FIXED (PLATE WELDED TO VESSEL)
    [0, element_height]             # Node 4 (top-left) - FREE 
], dtype=float)

# DOF
# 4 NODES X 2 DIRECTIONS AT EACH NODE = 8 DOF
dof_labels = ['u_1', 'v_1', 'u_2', 'v_2', 'u_3', 'v_3', 'u_4', 'v_4']

print(f"\nNode Coordinates (LUG + PAD PLATE):")
print(f"  Node 1: ({nodes[0,0]:6.2f} mm, {nodes[0,1]:6.2f} mm) - Bottom-left (FREE)")
print(f"  Node 2: ({nodes[1,0]:6.2f} mm, {nodes[1,1]:6.2f} mm) - Bottom-right (FIXED - PLATE WELDED TO VESSEL)")
print(f"  Node 3: ({nodes[2,0]:6.2f} mm, {nodes[2,1]:6.2f} mm) - Top-right (FIXED - PLATE WELDED TO VESSEL)")
print(f"  Node 4: ({nodes[3,0]:6.2f} mm, {nodes[3,1]:6.2f} mm) - Top-left (FREE)")

# ==============================================================================
# STEP 1: SHAPE FUNCTIONS IN NATURAL COORDINATES (s, t)

print("\n" + "="*120)
print("STEP 1: SHAPE FUNCTIONS IN NATURAL COORDINATES (s, t)")
print("="*120)

print("\nFor a 4-node bilinear quadrilateral element:")
print("  Natural coordinate domain: -1 <= s <= +1, -1 <= t <= +1")
print("  Node numbering in natural coordinates:")
print("    Node 1: (s,t) = (-1,-1) -> bottom-left")
print("    Node 2: (s,t) = (+1,-1) -> bottom-right")
print("    Node 3: (s,t) = (+1,+1) -> top-right")
print("    Node 4: (s,t) = (-1,+1) -> top-left")

print("\n  The general form for a 4-node bilinear element is:")
print("    N_i(s,t) = 0.25(1 + s*s_i)(1 + t*t_i)")
print("    where s_i and t_i are the natural coordinates at each node (+-1)")
print("")
print("    This formula makes sure:")
print("      - N_i(node i) = 1  (shape function = 1 at its own node)")
print("      - N_i(node j) = 0  (shape function = 0 at other nodes)")
print("      - Sum(all N_i) = 1 (partition of unity)")

print("\n  Now for each node individually:")
print("    Node 1: s_1=-1, t_1=-1")
print("      N_1(s,t) = 0.25(1 + s*(-1))(1 + t*(-1))")
print("               = 0.25(1 - s)(1 - t)")
print("               = 0.25(1 - s - t + st)")
print("")
print("    Node 2: s_2=+1, t_2=-1")
print("      N_2(s,t) = 0.25(1 + s*(+1))(1 + t*(-1))")
print("               = 0.25(1 + s)(1 - t)")
print("               = 0.25(1 + s - t - st)")
print("")
print("    Node 3: s_3=+1, t_3=+1")
print("      N_3(s,t) = 0.25(1 + s*(+1))(1 + t*(+1))")
print("               = 0.25(1 + s)(1 + t)")
print("               = 0.25(1 + s + t + st)")
print("")
print("    Node 4: s_4=-1, t_4=+1")
print("      N_4(s,t) = 0.25(1 + s*(-1))(1 + t*(+1))")
print("               = 0.25(1 - s)(1 + t)")
print("               = 0.25(1 - s + t - st)")

print("\n  Let me verify that all shape functions sum to 1:")
print("    Sum N_i = 0.25[(1-s)(1-t) + (1+s)(1-t) + (1+s)(1+t) + (1-s)(1+t)]")
print("          = 0.25[(1-t)[(1-s)+(1+s)] + (1+t)[(1+s)+(1-s)]]")
print("          = 0.25[(1-t)*2 + (1+t)*2]")
print("          = 0.25[2 - 2t + 2 + 2t]")
print("          = 0.25 * 4 = 1 OK")

# STEP 1B: Define shape functions [N] -> IN NATURAL COORDINATE (s,t)
def shape_functions(s, t):
    """Calculate shape functions at (s, t)
    
    Each shape function is calculated from the general formula:
    N_i = 0.25(1 + s*s_i)(1 + t*t_i)
    where s_i, t_i are the natural coordinates at node i (+-1)
    """
    # Node 1: (s,t) at (-1,-1)
    # N_1 = 0.25(1-s)(1-t)
    N1 = 0.25 * (1 - s) * (1 - t)
    
    # Node 2: (s,t) at (+1,-1)
    # N_2 = 0.25(1+s)(1-t)
    N2 = 0.25 * (1 + s) * (1 - t)
    
    # Node 3: (s,t) at (+1,+1)
    # N_3 = 0.25(1+s)(1+t)
    N3 = 0.25 * (1 + s) * (1 + t)
    
    # Node 4: (s,t) at (-1,+1)
    # N_4 = 0.25(1-s)(1+t)
    N4 = 0.25 * (1 - s) * (1 + t)
    
    return np.array([N1, N2, N3, N4])

# STEP 1D: Check shape functions [N] ARE CORRECT
N_center = shape_functions(0, 0)
sum_N = np.sum(N_center)

print(f"\nAt the element center (s=0, t=0):")
print(f"  N_1 = 0.25(1-0)(1-0) = 0.25")
print(f"  N_2 = 0.25(1+0)(1-0) = 0.25")
print(f"  N_3 = 0.25(1+0)(1+0) = 0.25")
print(f"  N_4 = 0.25(1-0)(1+0) = 0.25")
print(f"  Shape functions: N_1 = N_2 = N_3 = N_4 = {N_center[0]:.3f}")
print(f"  Sum of Nᵢ = {sum_N:.3f}  (Should be 1.0) OK")

# ==============================================================================
# STEP 1C: FIND SHAPE FUNCTIONS [N] DERIVATIVES (dN/ds and dN/dt)

print("\n" + "="*120)
print("STEP 1C: SHAPE FUNCTION DERIVATIVES (dN/ds and dN/dt)")
print("="*120)

print("\nTaking derivatives with respect to natural coordinates:")
print("\n  For N_1 = 0.25(1-s)(1-t):")
print("    dN_1/ds = 0.25 * d/ds[(1-s)(1-t)]")
print("            = 0.25 * (-1)(1-t)")
print("            = -0.25(1-t)")
print("")
print("    dN_1/dt = 0.25 * d/dt[(1-s)(1-t)]")
print("            = 0.25 * (1-s)(-1)")
print("            = -0.25(1-s)")

print("\n  For N_2 = 0.25(1+s)(1-t):")
print("    dN_2/ds = 0.25 * d/ds[(1+s)(1-t)]")
print("            = 0.25 * (1)(1-t)")
print("            = +0.25(1-t)")
print("")
print("    dN_2/dt = 0.25 * d/dt[(1+s)(1-t)]")
print("            = 0.25 * (1+s)(-1)")
print("            = -0.25(1+s)")

print("\n  For N_3 = 0.25(1+s)(1+t):")
print("    dN_3/ds = 0.25 * d/ds[(1+s)(1+t)]")
print("            = 0.25 * (1)(1+t)")
print("            = +0.25(1+t)")
print("")
print("    dN_3/dt = 0.25 * d/dt[(1+s)(1+t)]")
print("            = 0.25 * (1+s)(1)")
print("            = +0.25(1+s)")

print("\n  For N_4 = 0.25(1-s)(1+t):")
print("    dN_4/ds = 0.25 * d/ds[(1-s)(1+t)]")
print("            = 0.25 * (-1)(1+t)")
print("            = -0.25(1+t)")
print("")
print("    dN_4/dt = 0.25 * d/dt[(1-s)(1+t)]")
print("            = 0.25 * (1-s)(1)")
print("            = +0.25(1-s)")

def shape_function_derivatives_natural(s, t):
    """Calculate dN/ds and dN/dt in natural coordinates
    
    Using product rule: d/dx[u*v] = u'*v + u*v'
    where u and v are functions of (s,t)
    """
    # dN/ds derivatives
    dN1_ds = -0.25 * (1 - t)      # d/ds[0.25(1-s)(1-t)]
    dN2_ds = 0.25 * (1 - t)       # d/ds[0.25(1+s)(1-t)]
    dN3_ds = 0.25 * (1 + t)       # d/ds[0.25(1+s)(1+t)]
    dN4_ds = -0.25 * (1 + t)      # d/ds[0.25(1-s)(1+t)]
    
    dN_ds = np.array([dN1_ds, dN2_ds, dN3_ds, dN4_ds])
    
    # dN/dt derivatives
    dN1_dt = -0.25 * (1 - s)      # d/dt[0.25(1-s)(1-t)]
    dN2_dt = -0.25 * (1 + s)      # d/dt[0.25(1+s)(1-t)]
    dN3_dt = 0.25 * (1 + s)       # d/dt[0.25(1+s)(1+t)]
    dN4_dt = 0.25 * (1 - s)       # d/dt[0.25(1-s)(1+t)]
    
    dN_dt = np.array([dN1_dt, dN2_dt, dN3_dt, dN4_dt])
    
    return dN_ds, dN_dt

dN_ds_center, dN_dt_center = shape_function_derivatives_natural(0, 0)

print(f"\nAt center (s=0, t=0):")
print(f"  dN_1/ds = -0.25(1-0) = -0.25")
print(f"  dN_2/ds = +0.25(1-0) = +0.25")
print(f"  dN_3/ds = +0.25(1+0) = +0.25")
print(f"  dN_4/ds = -0.25(1+0) = -0.25")
print(f"\n  [dN/ds] = {dN_ds_center}")
print(f"  [dN/dt] = {dN_dt_center}")

# ============================================================================
# SHAPE FUNCTION DERIVATIVES AS MATRICES
# ============================================================================

print("\n" + "="*120)
print("SHAPE FUNCTION DERIVATIVES - MATRIX FORM")
print("="*120)

print("\nDERIVATIVES WITH RESPECT TO NATURAL COORDINATES:")
print("\n  dN_1/ds = -0.25(1-t)        dN_1/dt = -0.25(1-s)")
print("  dN_2/ds = +0.25(1-t)        dN_2/dt = -0.25(1+s)")
print("  dN_3/ds = +0.25(1+t)        dN_3/dt = +0.25(1+s)")
print("  dN_4/ds = -0.25(1+t)        dN_4/dt = +0.25(1-s)")

print("\n  MATRIX FORM [dN/ds, dN/dt]:")
print("    [[-0.25(1-t)  -0.25(1-s) ]")
print("     [+0.25(1-t)  -0.25(1+s)]")
print("     [+0.25(1+t)  +0.25(1+s)]")
print("     [-0.25(1+t)  +0.25(1-s)]]")

print("\n  AT CENTER (s=0, t=0):")
print("\n  [dN/ds, dN/dt]|_0,_0 =")
print("    [[-0.25  -0.25]")
print("     [+0.25  -0.25]")
print("     [+0.25  +0.25]")
print("     [-0.25  +0.25]]")

# ==============================================================================
# STEP 2: JACOBIAN MATRIX [J] AND COORDINATE TRANSFORMATION

print("\n" + "="*120)
print("STEP 2: JACOBIAN MATRIX [J] AND COORDINATE TRANSFORMATION")
print("="*120)

print("\nJacobian matrix relates natural to physical coordinates:")
print("  The Jacobian matrix contains partial derivatives of (x,y) w.r.t (s,t)")
print("")
print("  [J] = [dx/ds  dy/ds]")
print("        [dx/dt  dy/dt]")

def calculate_jacobian(s, t, nodes):
    """Calculate Jacobian matrix at (s, t)
    
    DERIVATION:
    For an isoparametric element:
      x(s,t) = Sum N_i(s,t) * x_i
      y(s,t) = Sum N_i(s,t) * y_i
    
    Therefore:
      dx/ds = Sum (dN_i/ds) * x_i
      dy/ds = Sum (dN_i/ds) * y_i
      dx/dt = Sum (dN_i/dt) * x_i
      dy/dt = Sum (dN_i/dt) * y_i
    """
    dN_ds, dN_dt = shape_function_derivatives_natural(s, t)
    
    # STEP 2A: ORGANIZE JACOBIAN MATRIX [J]
    # J[0,0] = dx/ds = Sum(dN_i/ds * x_i)
    dx_ds = (dN_ds[0] * nodes[0, 0] + 
             dN_ds[1] * nodes[1, 0] + 
             dN_ds[2] * nodes[2, 0] + 
             dN_ds[3] * nodes[3, 0])
    
    # J[0,1] = dy/ds = Sum(dN_i/ds * y_i)
    dy_ds = (dN_ds[0] * nodes[0, 1] + 
             dN_ds[1] * nodes[1, 1] + 
             dN_ds[2] * nodes[2, 1] + 
             dN_ds[3] * nodes[3, 1])
    
    # J[1,0] = dx/dt = Sum(dN_i/dt * x_i)
    dx_dt = (dN_dt[0] * nodes[0, 0] + 
             dN_dt[1] * nodes[1, 0] + 
             dN_dt[2] * nodes[2, 0] + 
             dN_dt[3] * nodes[3, 0])
    
    # J[1,1] = dy/dt = Sum(dN_i/dt * y_i)
    dy_dt = (dN_dt[0] * nodes[0, 1] + 
             dN_dt[1] * nodes[1, 1] + 
             dN_dt[2] * nodes[2, 1] + 
             dN_dt[3] * nodes[3, 1])
    
    J = np.zeros((2, 2))
    J[0, 0] = dx_ds
    J[0, 1] = dy_ds
    J[1, 0] = dx_dt
    J[1, 1] = dy_dt
    
    return J

# STEP 2B: CALCULATE JACOBIAN MATRIX [J] AT CENTER
J_center = calculate_jacobian(0, 0, nodes)
det_J = J_center[0, 0] * J_center[1, 1] - J_center[0, 1] * J_center[1, 0]
J_inv = np.linalg.inv(J_center)

print(f"\nAt the center (s=0, t=0):")
print(f"  Using nodes: {nodes}")
print(f"  dN/ds at center = {dN_ds_center}")
print(f"  dN/dt at center = {dN_dt_center}")

print(f"\n  dx/ds = Sum(dN_i/ds * x_i)")
print(f"        = ({dN_ds_center[0]:.2f})({nodes[0,0]:.1f}) + ({dN_ds_center[1]:.2f})({nodes[1,0]:.1f}) + "
      f"({dN_ds_center[2]:.2f})({nodes[2,0]:.1f}) + ({dN_ds_center[3]:.2f})({nodes[3,0]:.1f})")
print(f"        = {J_center[0,0]:.1f} mm")

print(f"\n  dy/ds = Sum(dN_i/ds * y_i)")
print(f"        = ({dN_ds_center[0]:.2f})({nodes[0,1]:.1f}) + ({dN_ds_center[1]:.2f})({nodes[1,1]:.1f}) + "
      f"({dN_ds_center[2]:.2f})({nodes[2,1]:.1f}) + ({dN_ds_center[3]:.2f})({nodes[3,1]:.1f})")
print(f"        = {J_center[0,1]:.1f} mm")

print(f"\n  dx/dt = Sum(dN_i/dt * x_i)")
print(f"        = ({dN_dt_center[0]:.2f})({nodes[0,0]:.1f}) + ({dN_dt_center[1]:.2f})({nodes[1,0]:.1f}) + "
      f"({dN_dt_center[2]:.2f})({nodes[2,0]:.1f}) + ({dN_dt_center[3]:.2f})({nodes[3,0]:.1f})")
print(f"        = {J_center[1,0]:.1f} mm")

print(f"\n  dy/dt = Sum(dN_i/dt * y_i)")
print(f"        = ({dN_dt_center[0]:.2f})({nodes[0,1]:.1f}) + ({dN_dt_center[1]:.2f})({nodes[1,1]:.1f}) + "
      f"({dN_dt_center[2]:.2f})({nodes[2,1]:.1f}) + ({dN_dt_center[3]:.2f})({nodes[3,1]:.1f})")
print(f"        = {J_center[1,1]:.1f} mm")

# ============================================================================
# JACOBIAN MATRIX [J] AND INVERSE [J]⁻^1 - FULL FORMS
# ============================================================================

print("\n" + "="*120)
print("JACOBIAN MATRIX [J] AND INVERSE [J]⁻^1 - FULL MATRIX FORMS")
print("="*120)

print(f"\nJacobian Matrix [J] at center (s=0, t=0):")
print(f"\n  [J] = [dx/ds  dy/ds]     [{J_center[0,0]:+7.1f}  {J_center[0,1]:+7.1f}]")
print(f"        [dx/dt  dy/dt]  =  [{J_center[1,0]:+7.1f}  {J_center[1,1]:+7.1f}]  mm")

print(f"\nDeterminant calculation:")
print(f"  det(J) = (dx/ds)(dy/dt) - (dy/ds)(dx/dt)")
print(f"         = ({J_center[0,0]:.1f})({J_center[1,1]:.1f}) - ({J_center[0,1]:.1f})({J_center[1,0]:.1f})")
print(f"         = {det_J:.1f} mm^2")

print(f"\n  [J]⁻^1 = (1/{det_J:.1f}) [{J_center[1,1]:+7.1f}  {-J_center[0,1]:+7.1f}]")
print(f"                          [{-J_center[1,0]:+7.1f}  {J_center[0,0]:+7.1f}]")

print(f"\n        = [{J_inv[0,0]:+.8f}  {J_inv[0,1]:+.8f}]  1/mm")
print(f"          [{J_inv[1,0]:+.8f}  {J_inv[1,1]:+.8f}]")

# ==============================================================================
# STEP 3: STRAIN-DISPLACEMENT MATRIX [B]

print("\n" + "="*120)
print("STEP 3: STRAIN-DISPLACEMENT MATRIX [B]")
print("="*120)

print("\nThe B matrix relates strains to nodal displacements: {ε} = [B]{d}")

def calculate_B_matrix(s, t, nodes):
    """Calculate strain-displacement matrix [B]
    
    DERIVATION:
    Step 1: Get derivatives in natural coordinates
      dN_i/ds, dN_i/dt from shape functions
    
    Step 2: Get Jacobian and invert it
      [J]⁻^1 converts derivatives from natural to physical coordinates
    
    Step 3: Convert to physical coordinates using chain rule
      dN_i/dx = J_inv[0,0] * dN_i/ds + J_inv[0,1] * dN_i/dt
      dN_i/dy = J_inv[1,0] * dN_i/ds + J_inv[1,1] * dN_i/dt
    
    Step 4: Assemble [B] matrix using:
      ε_x  = du/dx  = Sum (dN_i/dx) u_i
      ε_y  = dv/dy  = Sum (dN_i/dy) v_i
      ε_xy = du/dy + dv/dx = Sum (dN_i/dy) u_i + Sum (dN_i/dx) v_i
    
    Therefore [B] has rows for each strain component
    and columns for each displacement DOF
    """
    dN_ds, dN_dt = shape_function_derivatives_natural(s, t)
    J = calculate_jacobian(s, t, nodes)
    J_inv = np.linalg.inv(J)
    det_J = np.linalg.det(J)
    
    # STEP 3A: CONVERT NATURAL COORDINATES (s,t) INTO PHYSICAL COORDINATES (x,y)
    # Using the chain rule to convert:
    dN_dx = np.zeros(4)
    dN_dy = np.zeros(4)
    
    for i in range(4):
        # dN_i/dx = J_inv[0,0] * dN_i/ds + J_inv[0,1] * dN_i/dt
        dN_dx[i] = J_inv[0, 0] * dN_ds[i] + J_inv[0, 1] * dN_dt[i]
        
        # dN_i/dy = J_inv[1,0] * dN_i/ds + J_inv[1,1] * dN_i/dt
        dN_dy[i] = J_inv[1, 0] * dN_ds[i] + J_inv[1, 1] * dN_dt[i]
    
    # STEP 3B: ASSEMBLE STRAIN DISPLACEMENT MATRIX [B]
    # [B] is 3 rows (3 strain components) * 8 columns (8 DOF)
    # For node i, DOF pair is (2i, 2i+1) = (u_i, v_i)
    
    B = np.zeros((3, 8))
    
    for i in range(4):
        # Row 1: ε_x = du/dx
        # ε_x comes from displacement u_i at DOF 2i
        B[0, 2*i] = dN_dx[i]
        
        # Row 2: ε_y = dv/dy
        # ε_y comes from displacement v_i at DOF 2i+1
        B[1, 2*i+1] = dN_dy[i]
        
        # Row 3: ε_xy = du/dy + dv/dx
        # First term: du/dy comes from u_i at DOF 2i
        B[2, 2*i] = dN_dy[i]
        # Second term: dv/dx comes from v_i at DOF 2i+1
        B[2, 2*i+1] = dN_dx[i]
    
    return B, det_J

# STEP 3C: CALCULATE STRAIN DISPLACEMENT MATRIX [B] AT CENTER
B_center, _ = calculate_B_matrix(0, 0, nodes)

print(f"\nAt the center (s=0, t=0):")
print(f"  Step 1: Get dN/ds and dN/dt (from shape function derivatives)")
print(f"    Already calculated: dN/ds = {dN_ds_center}")
print(f"                       dN/dt = {dN_dt_center}")

print(f"\n  Step 2: Get J_inv (from Jacobian inverse)")
print(f"    Already calculated: J_inv = ")
for row in J_inv:
    print(f"      {row}")

print(f"\n  Step 3: Convert to physical coordinates using chain rule")
print(f"    dN_i/dx = J_inv[0,0] * dN_i/ds + J_inv[0,1] * dN_i/dt")
print(f"    dN_i/dy = J_inv[1,0] * dN_i/ds + J_inv[1,1] * dN_i/dt")

print(f"\n[B] matrix at center (s=0, t=0):")
print(f"\nRow 1 (ε_x):  ", end="")
for j in range(8):
    print(f"{B_center[0,j]:+.6f}  ", end="")
print(" 1/mm")

print(f"Row 2 (ε_y):  ", end="")
for j in range(8):
    print(f"{B_center[1,j]:+.6f}  ", end="")
print(" 1/mm")

print(f"Row 3 (ε_xy): ", end="")
for j in range(8):
    print(f"{B_center[2,j]:+.6f}  ", end="")
print(" 1/mm")

# ============================================================================
# STRAIN-DISPLACEMENT MATRIX [B] - FULL MATRIX FORM
# ============================================================================

print("\n" + "="*120)
print("STRAIN-DISPLACEMENT MATRIX [B] - FULL MATRIX FORM")
print("="*120)

print("\nGeneral form for plane stress (3 strains * 8 DOF):")
print("\n  [B] = [dN_1/dx    0     dN_2/dx    0     dN_3/dx    0     dN_4/dx    0   ]")
print("        [  0    dN_1/dy    0     dN_2/dy    0     dN_3/dy    0     dN_4/dy]")
print("        [dN_1/dy  dN_1/dx  dN_2/dy  dN_2/dx  dN_3/dy  dN_3/dx  dN_4/dy  dN_4/dx]")

print("\nRow meanings:")
print("  Row 1: ε_x  = du/dx")
print("  Row 2: ε_y  = dv/dy")
print("  Row 3: ε_xy = du/dy + dv/dx")

print(f"\n[B] Matrix at center (s=0, t=0) - FULL MATRIX FORM:")
print(f"\n[B] = ")
for i in range(3):
    print(f"  Row {i+1}: ", end="")
    for j in range(8):
        print(f"{B_center[i,j]:+10.4f}  ", end="")
    if i == 0:
        print("1/mm (ε_x row: du/dx)")
    elif i == 1:
        print("1/mm (ε_y row: dv/dy)")
    else:
        print("1/mm (ε_xy row: du/dy + dv/dx)")

print("\n\nNumerical Matrix:")
print(f"  [{B_center[0,0]:+10.4f}  {B_center[0,1]:+10.4f}  {B_center[0,2]:+10.4f}  {B_center[0,3]:+10.4f}  "
      f"{B_center[0,4]:+10.4f}  {B_center[0,5]:+10.4f}  {B_center[0,6]:+10.4f}  {B_center[0,7]:+10.4f}]")
print(f"  [{B_center[1,0]:+10.4f}  {B_center[1,1]:+10.4f}  {B_center[1,2]:+10.4f}  {B_center[1,3]:+10.4f}  "
      f"{B_center[1,4]:+10.4f}  {B_center[1,5]:+10.4f}  {B_center[1,6]:+10.4f}  {B_center[1,7]:+10.4f}]")
print(f"  [{B_center[2,0]:+10.4f}  {B_center[2,1]:+10.4f}  {B_center[2,2]:+10.4f}  {B_center[2,3]:+10.4f}  "
      f"{B_center[2,4]:+10.4f}  {B_center[2,5]:+10.4f}  {B_center[2,6]:+10.4f}  {B_center[2,7]:+10.4f}]")

# ==============================================================================
# STEP 4: MATERIAL STIFFNESS MATRIX [D]

print("\n" + "="*120)
print("STEP 4: MATERIAL STIFFNESS MATRIX [D] - PLANE STRESS")
print("="*120)

print("\nFor plane stress:")

print("\nDERIVATION:")
print("  Assuming plane stress (σ_z = 0):")
print("")
print("  Using Hooke's Law:")
print("    σ_x = E/(1-nu^2) [ε_x + nu*ε_y]")
print("    σ_y = E/(1-nu^2) [nu*ε_x + ε_y]")
print("    σ_xy = E/(2(1+nu)) * ε_xy")
print("")
print("  In matrix form: {s} = [D]{ε}")
print("")
print("  where [D] = E/(1-nu^2) * [[1,    nu,    0],")
print("                          [nu,    1,    0],")
print("                          [0,    0,  a ]]")
print("")
print("  with a = (1-nu)/2")

# STEP 4A: CALCULATE MATERIAL STIFFNESS MATRIX [D]
# GIVEN VALUES: E = 209000 MPa, nu = 0.3
D_factor = E / (1 - nu**2)
alpha = (1 - nu) / 2

D = D_factor * np.array([
    [1, nu, 0],
    [nu, 1, 0],
    [0, 0, alpha]
])

print(f"\nCALCULATION:")
print(f"  D_factor = E / (1-nu^2)")
print(f"           = {E} / (1-{nu}^2)")
print(f"           = {E} / (1 - {nu**2:.4f})")
print(f"           = {E} / {1-nu**2:.4f}")
print(f"           = {D_factor:.2f} MPa")

print(f"\n  a = (1-nu)/2")
print(f"    = ({1}-{nu})/2")
print(f"    = {1-nu}/2")
print(f"    = {alpha:.4f}")

print(f"\n  D_3_3 = D_factor * a")
print(f"      = {D_factor:.2f} * {alpha:.4f}")
print(f"      = {D[2,2]:.2f} MPa")

# ============================================================================
# MATERIAL STIFFNESS MATRIX [D] - FULL MATRIX FORM
# ============================================================================

print("\n" + "="*120)
print("MATERIAL STIFFNESS MATRIX [D] - FULL MATRIX FORM")
print("="*120)

print("\nHooke's Law for Plane Stress: {s} = [D]{ε}")

print("\n  [σ_x ]   [D_1_1  D_1_2   0 ] [ε_x ]")
print("  [σ_y ] = [D_2_1  D_2_2   0 ] [ε_y ]")
print("  [σ_xy]   [ 0    0  D_3_3] [ε_xy]")

print(f"\nThe material constants:")
print(f"  E = {E} MPa (Young's modulus)")
print(f"  nu = {nu} (Poisson's ratio)")

print(f"\nSo the matrix is:")
print(f"  D_1_1 = D_2_2 = D_factor * 1 = {D[0,0]:.2f} MPa")
print(f"  D_1_2 = D_2_1 = D_factor * nu = {D_factor:.2f} * {nu} = {D[0,1]:.2f} MPa")
print(f"  D_3_3 = D_factor * a = {D_factor:.2f} * {alpha:.4f} = {D[2,2]:.2f} MPa")

print(f"\n  [D] = [{D[0,0]:+13.2f}  {D[0,1]:+13.2f}  {D[0,2]:+13.2f}] MPa")
print(f"        [{D[1,0]:+13.2f}  {D[1,1]:+13.2f}  {D[1,2]:+13.2f}]")
print(f"        [{D[2,0]:+13.2f}  {D[2,1]:+13.2f}  {D[2,2]:+13.2f}]")

# ==============================================================================
# STEP 5: ELEMENT STIFFNESS MATRIX [K]

print("\n" + "="*120)
print("STEP 5: ELEMENT STIFFNESS MATRIX [K] USING GAUSS QUADRATURE")
print("="*120)

print("\nElement stiffness matrix: [K] = t∫∫[B]ᵀ[D][B] dA")

print("\nDERIVATION:")
print("  The stiffness matrix relates element forces to displacements:")
print("    {F} = [K]{u}")
print("")
print("  For a continuum element in FEA:")
print("    [K] = t ∫∫ [B]ᵀ [D] [B] det(J) ds dt")
print("    where:")
print("      t = thickness")
print("      [B] = strain-displacement matrix")
print("      [D] = material stiffness matrix")
print("      det(J) = Jacobian determinant (maps ds dt to dx dy)")
print("      Integration over natural coordinates [-1,+1]*[-1,+1]")
print("")
print("  We use 2*2 Gauss quadrature for numerical integration:")
print("    ∫∫ f(s,t) ds dt ≈ Sum w_i * f(s_i, t_i) * det(J)")
print("")
print("  Gauss points for 2*2 quadrature:")
print("    Points: (s,t) = (+-1/√3, +-1/√3)")
print("    Weights: w = 1.0 for each point")

gp_coord = 1.0 / np.sqrt(3)
gauss_points = np.array([
    [-gp_coord, -gp_coord],
    [+gp_coord, -gp_coord],
    [+gp_coord, +gp_coord],
    [-gp_coord, +gp_coord]
])
weights = np.array([1.0, 1.0, 1.0, 1.0])

print(f"\nGauss point locations: s, t = +-{gp_coord:.9f} (≈ +-0.577350)")
print(f"Integration weights: w_i = 1.0 for all 4 points")

# STEP 5C: CALCULATE ELEMENT STIFFNESS MATRIX [K]
K = np.zeros((8, 8))

print(f"\nIntegration at each Gauss point:")
print("-"*120)
print("For each Gauss point:")
print("  1. Calculate [B] and det(J)")
print("  2. Calculate contribution: t * w * [B]ᵀ * [D] * [B] * det(J)")
print("  3. Add to total [K]")
print("-"*120)

for gp_num, (s, t) in enumerate(gauss_points):
    weight = weights[gp_num]
    B_gp, det_J_gp = calculate_B_matrix(s, t, nodes)
    
    # Calculate stiffness contribution
    # K_contribution = thickness * weight * B^T @ D @ B * det(J)
    K_contribution = thickness * weight * B_gp.T @ D @ B_gp * det_J_gp
    K += K_contribution
    
    print(f"GP{gp_num+1}: s={s:+.6f}, t={t:+.6f}, w={weight:.1f}, det(J)={det_J_gp:.4f} mm^2")

print("\n" + "="*120)
print("ASSEMBLED ELEMENT STIFFNESS MATRIX [K]")
print("="*120)

print(f"\nStiffness matrix [K] (N/mm):")
print(f"\n{'DOF':>6}", end="")
for j in range(8):
    print(f"{dof_labels[j]:>13}", end="")
print()
print("-" * 110)
for i in range(8):
    print(f"{dof_labels[i]:>6}", end="")
    for j in range(8):
        print(f"{K[i,j]:+13.2e}", end="")
    print()

# ==============================================================================
# STEP 6: APPLY BOUNDARY CONDITIONS

print("\n" + "="*120)
print("STEP 6: APPLY BOUNDARY CONDITIONS")
print("="*120)

print("\nThe setup is:")
print("  Lug body (left, x=0 to 21mm) -> welded to -> Pad plate (right, x=21 to 36mm) -> welded to -> Vessel")

print("\nThe right edge is fixed (where the pad plate welds to the vessel): - where pad plate welds to vessel):")
print("  Node 2: u_2 = 0, v_2 = 0  (DOF 3, 4 fixed) - Bottom-right: pad to vessel")
print("  Node 3: u_3 = 0, v_3 = 0  (DOF 5, 6 fixed) - Top-right: pad to vessel")

print("\nThe left edge is free (outer surface of the lug): - outer surface of lug):")
print("  Node 1: u_1, v_1 free  (DOF 1, 2) - Bottom-left: lug outer edge")
print("  Node 4: u_4, v_4 free  (DOF 7, 8) - Top-left: lug outer edge (near hole)")

print("\nThe process:")
print("  Original system: [K]{u} = {F}  (8*8 matrix, 8 DOFs)")
print("  Apply BC: Fix DOFs 3,4,5,6 (u_2, v_2, u_3, v_3)")
print("  Extract rows/columns for free DOFs: 1,2,7,8 (u_1, v_1, u_4, v_4)")
print("  Reduced system: [K*]{u*} = {F*}  (4*4 matrix, 4 DOFs)")

fixed_dofs = [2, 3, 4, 5]  # Node 2: DOFs 2,3, Node 3: DOFs 4,5
free_dofs = [0, 1, 6, 7]   # Node 1: DOFs 0,1, Node 4: DOFs 6,7

K_reduced = K[np.ix_(free_dofs, free_dofs)]

print(f"\nReduced stiffness matrix [K*] (4*4):")
print(f"\n{'DOF':>6}", end="")
for idx in free_dofs:
    print(f"{dof_labels[idx]:>13}", end="")
print()
print("-" * 62)
for i, idx in enumerate(free_dofs):
    print(f"{dof_labels[idx]:>6}", end="")
    for j in range(4):
        print(f"{K_reduced[i,j]:+13.2e}", end="")
    print()

# ==============================================================================
# STEP 7: APPLY LOADS

print("\n" + "="*120)
print("STEP 7: APPLY LOADS - EQUIVALENT NODAL FORCES")
print("="*120)

print("\nFor the lifting load:")
print("  The hole is located in the lug body (left side)")
print("  For single-element approximation, load distributed along top edge")
print("  (In reality, load acts at the hole; here we approximate it)")

print(f"\nLoad calculation:")
print(f"  Total design force: {design_force:.2f} N")
print(f"  Applied at: Top edge (y = {element_height} mm)")
print(f"  Distribution: Equally to 2 top nodes (Node 3 and Node 4)")

print(f"\n  Force per node = Total force / 2")
print(f"                 = {design_force:.2f} / 2")
print(f"                 = {design_force/2:.2f} N (downward = negative Y-direction)")

F = np.zeros(8)
F[5] = -design_force / 2  # v_3 (Node 3: top-right) - downward
F[7] = -design_force / 2  # v_4 (Node 4: top-left) - downward

print(f"\nApplied force vector [F] (N) - EQUIVALENT NODAL FORCES:")
print(f"  DOF indices and directions:")
for i in range(8):
    if i % 2 == 0:
        print(f"  {dof_labels[i]:>6}: X-direction", end="")
    else:
        print(f"  {dof_labels[i]:>6}: Y-direction", end="")
    if F[i] != 0:
        print(f"  {F[i]:+10.2f} N  ← FORCE APPLIED")
    else:
        print(f"  {F[i]:+10.2f} N")

F_reduced = F[free_dofs]

print(f"\nReduced force vector [F*] (at free DOFs only):")
for i, idx in enumerate(free_dofs):
    print(f"  {dof_labels[idx]}: {F_reduced[i]:+10.2f} N")

# ==============================================================================
# STEP 8: SOLVE FOR DISPLACEMENTS

print("\n" + "="*120)
print("STEP 8: SOLVE FOR DISPLACEMENTS")
print("="*120)

print("\nSOLVING THE SYSTEM OF EQUATIONS:")
print("  [K*]{u*} = {F*}")
print("")
print("  where:")
print("    [K*] = reduced stiffness matrix (4*4)")
print("    {u*} = reduced displacement vector (4*1)")
print("    {F*} = reduced force vector (4*1)")
print("")
print("  Solution: {u*} = [K*]⁻^1 {F*}")
print("  (using Gaussian elimination)")

d_reduced = np.linalg.solve(K_reduced, F_reduced)

d = np.zeros(8)
d[free_dofs] = d_reduced

print(f"\nNodal displacements (mm):")
print(f"  Node 1: u_1 = {d[0]:+12.6f} mm, v_1 = {d[1]:+12.6f} mm  (FREE)")
print(f"  Node 2: u_2 = {d[2]:+12.6f} mm, v_2 = {d[3]:+12.6f} mm  (FIXED - constrained to zero)")
print(f"  Node 3: u_3 = {d[4]:+12.6f} mm, v_3 = {d[5]:+12.6f} mm  (FIXED - constrained to zero)")
print(f"  Node 4: u_4 = {d[6]:+12.6f} mm, v_4 = {d[7]:+12.6f} mm  (FREE)")

max_displacement = np.max(np.abs(d[free_dofs]))
max_disp_idx = np.argmax(np.abs(d[free_dofs]))
max_disp_dof = free_dofs[max_disp_idx]

print(f"\nMaximum displacement: {max_displacement:.6f} mm at DOF {max_disp_dof+1} ({dof_labels[max_disp_dof]})")

# ==============================================================================
# STEP 9: CALCULATE STRAINS

print("\n" + "="*120)
print("STEP 9: CALCULATE STRAINS")
print("="*120)

print("\nTo calculate strains:")
print("  {ε} = [B]{u}")
print("")
print("  where:")
print("    [B] = strain-displacement matrix (3*8)")
print("    {u} = displacement vector (8*1)")
print("    {ε} = strain vector (3*1) = [ε_x, ε_y, ε_xy]ᵀ")

strain_center = B_center @ d

print(f"\nAt the center point:")
print(f"  ε_x  = {strain_center[0]:+.8e}  (normal strain in x-direction)")
print(f"  ε_y  = {strain_center[1]:+.8e}  (normal strain in y-direction)")
print(f"  ε_xy = {strain_center[2]:+.8e}  (shear strain in xy-plane)")

print(f"\nAt all Gauss points:")
print("-"*80)
print("Point       ε_x                ε_y                ε_xy")
print("-"*80)

strains_all_gp = []
for gp_num, (s, t) in enumerate(gauss_points):
    B_gp, _ = calculate_B_matrix(s, t, nodes)
    strain_gp = B_gp @ d
    strains_all_gp.append(strain_gp)
    print(f"GP{gp_num+1}  {strain_gp[0]:+.6e}  {strain_gp[1]:+.6e}  {strain_gp[2]:+.6e}")

# ==============================================================================
# STEP 10: CALCULATE STRESSES

print("\n" + "="*120)
print("STEP 10: CALCULATE STRESSES")
print("="*120)

print("\nFor the stresses:")
print("  {s} = [D]{ε}")
print("")
print("  Using Hooke's Law:")
print("    σ_x  = D_1_1*ε_x + D_1_2*ε_y")
print("    σ_y  = D_2_1*ε_x + D_2_2*ε_y")
print("    σ_xy = D_3_3*ε_xy")

stress_center = D @ strain_center

print(f"\nAt the center point:")
print(f"  σ_x  = {stress_center[0]:+10.3f} MPa  (normal stress in x-direction)")
print(f"  σ_y  = {stress_center[1]:+10.3f} MPa  (normal stress in y-direction)")
print(f"  σ_xy = {stress_center[2]:+10.3f} MPa  (shear stress in xy-plane)")

# STEP 10B: CALCULATE VON MISES STRESS AT CENTER
print(f"\nThe Von Mises stress is:")
print(f"  σ_VM = √(σ_x^2 - σ_x*σ_y + σ_y^2 + 3*σ_xy^2)")
print(f"       = √({stress_center[0]:.1f}^2 - {stress_center[0]:.1f}*{stress_center[1]:.1f} + "
      f"{stress_center[1]:.1f}^2 + 3*{stress_center[2]:.1f}^2)")

sigma_vm_center = np.sqrt(
    stress_center[0]**2 - 
    stress_center[0]*stress_center[1] + 
    stress_center[1]**2 + 
    3*stress_center[2]**2
)

print(f"       = {sigma_vm_center:+10.3f} MPa")

print(f"\nAt all Gauss points:")
print("-"*100)
print("Point      σ_x (MPa)    σ_y (MPa)   σ_xy (MPa)   Von Mises (MPa)")
print("-"*100)

stresses_all_gp = []
max_vm_stress = 0
max_vm_location = 0

for gp_num, (s, t) in enumerate(gauss_points):
    B_gp, _ = calculate_B_matrix(s, t, nodes)
    strain_gp = B_gp @ d
    stress_gp = D @ strain_gp
    
    sigma_vm = np.sqrt(
        stress_gp[0]**2 - 
        stress_gp[0]*stress_gp[1] + 
        stress_gp[1]**2 + 
        3*stress_gp[2]**2
    )
    
    stresses_all_gp.append(stress_gp)
    
    if sigma_vm > max_vm_stress:
        max_vm_stress = sigma_vm
        max_vm_location = gp_num + 1
    
    print(f" GP{gp_num+1}    {stress_gp[0]:+10.3f}  {stress_gp[1]:+10.3f}  {stress_gp[2]:+10.3f}  {sigma_vm:+13.3f}")

print(f"\nMax Von Mises stress: {max_vm_stress:.3f} MPa at Gauss Point {max_vm_location}")

# ==============================================================================
# STEP 11: SAFETY FACTOR

print("\n" + "="*120)
print("STEP 11: SAFETY FACTOR ANALYSIS")
print("="*120)

print(f"\nMaterial strengths:")
print(f"  Yield Strength:              {yield_strength:.3f} MPa")
print(f"  Ultimate Tensile Strength:   {UTS:.3f} MPa")

print(f"\nMax Von Mises stress:    {max_vm_stress:.3f} MPa")

print(f"\nSafety Factor Calculation:")
print(f"  SF = Material Strength / Maximum Stress")

factor_of_safety_yield = yield_strength / max_vm_stress
factor_of_safety_uts = UTS / max_vm_stress

print(f"\n  Against Yield:")
print(f"    SF = {yield_strength:.1f} / {max_vm_stress:.1f} = {factor_of_safety_yield:.3f}")

print(f"\n  Against UTS:")
print(f"    SF = {UTS:.1f} / {max_vm_stress:.1f} = {factor_of_safety_uts:.3f}")

print(f"\nRequired SF (from coursework): {safety_factor:.1f}")

if factor_of_safety_yield >= safety_factor:
    status = "SAFE - SF meets requirement"
    detail = f"Material remains in elastic region (SF = {factor_of_safety_yield:.2f} >= {safety_factor})"
elif max_vm_stress < yield_strength:
    status = "MARGINAL - Below yield but SF insufficient"
    detail = f"SF = {factor_of_safety_yield:.2f} < required {safety_factor}"
elif max_vm_stress < UTS:
    status = "WARNING - Exceeds yield but below UTS"
    detail = "Plastic deformation will occur"
else:
    status = "X FAILURE - Exceeds ultimate tensile strength"
    detail = "Material will fail"

print(f"\nRESULT:")
print(f"  {status}")
print(f"  {detail}")

# ==============================================================================
# STEP 12: FORCE-STRAIN RELATIONSHIP

print("\n" + "="*120)
print("STEP 12: FORCE-STRAIN RELATIONSHIP")
print("="*120)

print("\nFor the parametric analysis, I varied the force from 0 to 3*design force")
print("  For each force level:")
print("    1. Build load vector")
print("    2. Solve for displacements")
print("    3. Calculate strains and stresses")
print("    4. Calculate Von Mises stress")

force_range = np.linspace(0, design_force * 3, 50)
strain_y_values = []
stress_y_values = []
vm_stress_values = []

for F_param in force_range:
    F_param_vec = np.zeros(8)
    F_param_vec[5] = -F_param / 2
    F_param_vec[7] = -F_param / 2
    F_param_reduced = F_param_vec[free_dofs]
    
    d_param = np.zeros(8)
    d_param[free_dofs] = np.linalg.solve(K_reduced, F_param_reduced)
    
    strain_param = B_center @ d_param
    stress_param = D @ strain_param
    vm_param = np.sqrt(
        stress_param[0]**2 - 
        stress_param[0]*stress_param[1] + 
        stress_param[1]**2 + 
        3*stress_param[2]**2
    )
    
    strain_y_values.append(strain_param[1])
    stress_y_values.append(stress_param[1])
    vm_stress_values.append(vm_param)

strain_y_values = np.array(strain_y_values)
stress_y_values = np.array(stress_y_values)
vm_stress_values = np.array(vm_stress_values)

idx_design = np.argmin(np.abs(force_range - design_force))

print(f"\nAt design force {design_force/1000:.1f} kN:")
print(f"  Strain ε_y:           {strain_y_values[idx_design]:.6e}")
print(f"  Stress σ_y:           {stress_y_values[idx_design]:.3f} MPa")
print(f"  Von Mises:           {vm_stress_values[idx_design]:.3f} MPa")

# ==============================================================================
# STEP 13: VISUALIZATION

print("\n" + "="*120)
print("STEP 13: GENERATE PLOTS")
print("="*120)

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# PLOT 1: FORCE VS STRAIN
ax1 = axes[0]
ax1.plot(strain_y_values * 1e6, force_range / 1000, 'b-', linewidth=2.5, label='Linear elastic response')
ax1.plot(strain_y_values[idx_design] * 1e6, design_force / 1000, 'ro', markersize=12, 
         label=f'Design load: {design_force/1000:.1f} kN', zorder=5)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.set_xlabel('Strain ε_y (microstrain, ue)', fontsize=11, fontweight='bold')
ax1.set_ylabel('Applied Force (kN)', fontsize=11, fontweight='bold')
ax1.set_title('Force vs Strain', fontsize=12, fontweight='bold')
ax1.legend(fontsize=10, loc='upper left', framealpha=0.95)

# PLOT 2: FORCE VS NORMAL STRESS
ax2 = axes[1]
ax2.plot(stress_y_values, force_range / 1000, 'g-', linewidth=2.5, label='Stress response')
ax2.axhline(y=design_force/1000, color='r', linestyle='--', linewidth=1.5, alpha=0.7, label='Design load')
ax2.plot(stress_y_values[idx_design], design_force/1000, 'ro', markersize=12, zorder=5)
ax2.grid(True, alpha=0.3, linestyle='--')
ax2.set_xlabel('Stress σ_y (MPa)', fontsize=11, fontweight='bold')
ax2.set_ylabel('Applied Force (kN)', fontsize=11, fontweight='bold')
ax2.set_title('Force vs Normal Stress', fontsize=12, fontweight='bold')
ax2.legend(fontsize=10, loc='upper left', framealpha=0.95)

# PLOT 3: VON MISES VS FORCE
ax3 = axes[2]
ax3.plot(force_range / 1000, vm_stress_values, 'purple', linewidth=2.5, label='Von Mises stress')
ax3.axhline(y=yield_strength, color='r', linestyle='--', linewidth=2, label=f'Yield strength: {yield_strength} MPa')
ax3.axvline(x=design_force/1000, color='gray', linestyle=':', linewidth=1.5, alpha=0.7, label='Design load')
ax3.plot(design_force/1000, vm_stress_values[idx_design], 'ro', markersize=12, zorder=5)
ax3.grid(True, alpha=0.3, linestyle='--')
ax3.set_xlabel('Applied Force (kN)', fontsize=11, fontweight='bold')
ax3.set_ylabel('Von Mises Stress (MPa)', fontsize=11, fontweight='bold')
ax3.set_title('Von Mises Stress vs Force', fontsize=12, fontweight='bold')
ax3.legend(fontsize=10, loc='upper left', framealpha=0.95)

plt.tight_layout()
plt.savefig('FEA_Analysis_Results_TASK1.png', dpi=150, bbox_inches='tight')
print("\nPlots saved as 'FEA_Analysis_Results_TASK1.png'")
plt.show()

# ==============================================================================
# SUMMARY

print("\n" + "="*120)
print("ANALYSIS SUMMARY")
print("="*120)

print(f"""
MODEL CONFIGURATION (LUG + PAD PLATE ASSEMBLY):
  Element represents:     Complete assembly (lug body + pad plate)
  Lug body width:         {lug_width} mm (dimension 'a')
  Pad plate width:        {pad_width} mm
  Total width:            {element_width} mm
  Height:                 {element_height} mm (dimension 'b')
  Thickness:              {thickness} mm (dimension 'c')
  Material:               S355JR Steel
  Element type:           4-node bilinear quadrilateral (plane stress)
  Nodes:                  4
  DOFs:                   8 (2 per node)
  
BOUNDARY CONDITIONS:
  Fixed:                  Right edge (Nodes 2 & 3) - pad plate welded to vessel
  Free:                   Left edge (Nodes 1 & 4) - lug outer surface
  
LOADING CONDITIONS:
  Vessel mass:            {vessel_mass} tonne
  Safety factor:          {safety_factor}
  Design force:           {design_force/1000:.1f} kN
  Load distribution:      Equivalent nodal forces at top edge

RESULTS:
  Max displacement:       {max_displacement:.6f} mm at {dof_labels[max_disp_dof]}
  Max strain ε_y:         {strain_center[1]:.6e}
  Max stress σ_y:         {stress_center[1]:.3f} MPa
  Max Von Mises:          {max_vm_stress:.3f} MPa (at GP{max_vm_location})
  
SAFETY:
  SF (Yield):             {factor_of_safety_yield:.3f}
  Required SF:            {safety_factor:.1f}
  Status:                 {status}
""")

print("="*120)
print("END OF ANALYSIS - LUG + PAD PLATE ASSEMBLY CONFIGURATION")
print("="*120)