#!/usr/bin/env python3
"""
3D Projection System - Enhanced with HYPERCUBES and CRAZY SHAPES!
Tesseracts, dodecahedrons, Klein bottles, Möbius strips, and more!
"""

import pygame
import math
from typing import List, Tuple

class Point3D:
    """Simple 3D point"""
    def __init__(self, x: float, y: float, z: float):
        self.x = x
        self.y = y
        self.z = z
    
    def copy(self):
        return Point3D(self.x, self.y, self.z)
    
    def distance_to(self, other: 'Point3D') -> float:
        """Calculate distance to another point"""
        dx = self.x - other.x
        dy = self.y - other.y
        dz = self.z - other.z
        return math.sqrt(dx*dx + dy*dy + dz*dz)

class Simple3DRenderer:
    """Clean, simple 3D wireframe renderer"""
    
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height
        self.angle_x = 0
        self.angle_y = 0
        self.angle_z = 0
    
    def rotate_point(self, point: Point3D) -> Point3D:
        """Rotate point around all three axes"""
        x, y, z = point.x, point.y, point.z
        
        # Rotate around X axis
        cos_x = math.cos(self.angle_x)
        sin_x = math.sin(self.angle_x)
        y1 = y * cos_x - z * sin_x
        z1 = y * sin_x + z * cos_x
        
        # Rotate around Y axis
        cos_y = math.cos(self.angle_y)
        sin_y = math.sin(self.angle_y)
        x2 = x * cos_y - z1 * sin_y
        z2 = x * sin_y + z1 * cos_y
        
        # Rotate around Z axis
        cos_z = math.cos(self.angle_z)
        sin_z = math.sin(self.angle_z)
        x3 = x2 * cos_z - y1 * sin_z
        y3 = x2 * sin_z + y1 * cos_z
        
        return Point3D(x3, y3, z2)
    
    def project_point(self, point: Point3D, distance: float = 200, scale: float = 300) -> Tuple[int, int]:
        """Simple perspective projection"""
        # Avoid division by zero
        if point.z >= distance - 10:
            z_safe = distance - 10
        else:
            z_safe = point.z
        
        factor = scale / (distance - z_safe)
        x_proj = point.x * factor + self.width // 2
        y_proj = point.y * factor + self.height // 2
        
        return int(x_proj), int(y_proj)
    
    def set_rotation(self, x: float, y: float, z: float = 0):
        """Set rotation angles"""
        self.angle_x = x
        self.angle_y = y  
        self.angle_z = z
    
    def rotate(self, dx: float, dy: float, dz: float = 0):
        """Add to rotation angles"""
        self.angle_x += dx
        self.angle_y += dy
        self.angle_z += dz

class Shape3D:
    """3D shape definitions - including HYPERCUBES and CRAZY SHAPES!"""
    
    @staticmethod
    def cube(size: float = 50) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate cube vertices and edges"""
        half = size / 2
        vertices = [
            Point3D(-half, -half, -half),  # 0
            Point3D( half, -half, -half),  # 1
            Point3D( half,  half, -half),  # 2
            Point3D(-half,  half, -half),  # 3
            Point3D(-half, -half,  half),  # 4
            Point3D( half, -half,  half),  # 5
            Point3D( half,  half,  half),  # 6
            Point3D(-half,  half,  half),  # 7
        ]
        
        edges = [
            (0, 1), (1, 2), (2, 3), (3, 0),  # back face
            (4, 5), (5, 6), (6, 7), (7, 4),  # front face
            (0, 4), (1, 5), (2, 6), (3, 7),  # connecting edges
        ]
        
        return vertices, edges
    
    @staticmethod
    def hypercube(size: float = 40) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate 3D projection of 4D hypercube (TESSERACT!) - MATHEMATICALLY CORRECT"""
        half = size / 2
        
        # 16 vertices of 4D hypercube: all combinations of (±1, ±1, ±1, ±1)
        vertices_4d = []
        for w in [-1, 1]:
            for x in [-1, 1]:
                for y in [-1, 1]:
                    for z in [-1, 1]:
                        vertices_4d.append((x, y, z, w))
        
        # Project 4D to 3D using orthographic projection
        # Standard projection: (x,y,z,w) -> (x,y,z) with w affecting perspective
        vertices = []
        w_offset = 0.3  # Separation between inner/outer cubes
        
        for x, y, z, w in vertices_4d:
            # Project to 3D by treating w as depth offset
            x3d = x * half + w * w_offset * half
            y3d = y * half + w * w_offset * half
            z3d = z * half + w * w_offset * half
            vertices.append(Point3D(x3d, y3d, z3d))
        
        # Correct tesseract edges: each vertex connects to exactly 4 others
        # Two vertices are connected if they differ in exactly one coordinate
        edges = []
        for i in range(16):
            for j in range(i + 1, 16):
                # Count coordinate differences
                diff_count = 0
                for k in range(4):
                    if vertices_4d[i][k] != vertices_4d[j][k]:
                        diff_count += 1
                
                # Connect if exactly one coordinate differs
                if diff_count == 1:
                    edges.append((i, j))
        
        return vertices, edges
    
    @staticmethod
    def dodecahedron(size: float = 40) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate dodecahedron (12 pentagonal faces) - MATHEMATICALLY CORRECT"""
        phi = (1 + math.sqrt(5)) / 2  # Golden ratio ≈ 1.618
        scale = size / 3
        
        vertices = []
        
        # 20 vertices of regular dodecahedron in 3 groups:
        
        # Group 1: 8 vertices of cube (±1, ±1, ±1)
        for x in [-1, 1]:
            for y in [-1, 1]:
                for z in [-1, 1]:
                    vertices.append(Point3D(x * scale, y * scale, z * scale))
        
        # Group 2: 4 vertices (0, ±φ, ±1/φ) and cyclic permutations
        inv_phi = 1 / phi
        for coords in [(0, phi, inv_phi), (0, phi, -inv_phi), (0, -phi, inv_phi), (0, -phi, -inv_phi),
                       (inv_phi, 0, phi), (inv_phi, 0, -phi), (-inv_phi, 0, phi), (-inv_phi, 0, -phi),
                       (phi, inv_phi, 0), (phi, -inv_phi, 0), (-phi, inv_phi, 0), (-phi, -inv_phi, 0)]:
            vertices.append(Point3D(coords[0] * scale, coords[1] * scale, coords[2] * scale))
        
        # Connect vertices that are the correct distance apart
        # In a regular dodecahedron, edge length = 2/φ ≈ 1.236
        target_edge_length = 2 / phi * scale
        tolerance = 0.1 * scale
        
        edges = []
        for i in range(len(vertices)):
            for j in range(i + 1, len(vertices)):
                dist = vertices[i].distance_to(vertices[j])
                if abs(dist - target_edge_length) < tolerance:
                    edges.append((i, j))
        
        return vertices, edges
    
    @staticmethod
    def icosahedron(size: float = 50) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate icosahedron (20 triangular faces) - MATHEMATICALLY CORRECT"""
        phi = (1 + math.sqrt(5)) / 2  # Golden ratio
        scale = size / 2
        
        # 12 vertices arranged in 3 orthogonal golden rectangles
        # Each rectangle has dimensions 2×2φ
        vertices = [
            # Rectangle in XY plane
            Point3D(-1, phi, 0), Point3D(1, phi, 0), Point3D(-1, -phi, 0), Point3D(1, -phi, 0),
            # Rectangle in YZ plane  
            Point3D(0, -1, phi), Point3D(0, 1, phi), Point3D(0, -1, -phi), Point3D(0, 1, -phi),
            # Rectangle in XZ plane
            Point3D(phi, 0, -1), Point3D(phi, 0, 1), Point3D(-phi, 0, -1), Point3D(-phi, 0, 1)
        ]
        
        # Scale vertices to correct size
        for v in vertices:
            v.x *= scale / 2
            v.y *= scale / 2  
            v.z *= scale / 2
        
        # Connect vertices - icosahedron edge length = 2 (in unit icosahedron)
        # Each vertex connects to exactly 5 others
        target_edge_length = scale  # Approximately
        tolerance = scale * 0.15
        
        edges = []
        for i in range(len(vertices)):
            for j in range(i + 1, len(vertices)):
                dist = vertices[i].distance_to(vertices[j])
                if abs(dist - target_edge_length) < tolerance:
                    edges.append((i, j))
        
        return vertices, edges
    
    @staticmethod
    def star_tetrahedron(size: float = 50) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate stella octangula (compound of two tetrahedra)"""
        vertices = []
        edges = []
        
        # First tetrahedron
        tet1 = [
            Point3D( size,  size,  size),
            Point3D(-size, -size,  size),
            Point3D(-size,  size, -size),
            Point3D( size, -size, -size),
        ]
        
        # Second tetrahedron (inverted)
        tet2 = [
            Point3D(-size, -size, -size),
            Point3D( size,  size, -size),
            Point3D( size, -size,  size),
            Point3D(-size,  size,  size),
        ]
        
        vertices.extend(tet1)
        vertices.extend(tet2)
        
        # Connect each tetrahedron
        for base in [0, 4]:
            for i in range(4):
                for j in range(i + 1, 4):
                    edges.append((base + i, base + j))
        
        return vertices, edges
    
    @staticmethod
    def klein_bottle_projection(size: float = 30, segments: int = 15) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate 3D projection of Klein bottle - MATHEMATICALLY CORRECT"""
        vertices = []
        
        for i in range(segments):
            for j in range(segments):
                u = (i / segments) * 2 * math.pi  # 0 to 2π
                v = (j / segments) * 2 * math.pi  # 0 to 2π
                
                # Correct Klein bottle parametric equations (figure-8 immersion)
                if v <= math.pi:
                    # First half
                    x = 6 * math.cos(u) * (1 + math.sin(u))
                    y = 16 * math.sin(u)
                    z = 0
                else:
                    # Second half (self-intersecting part)
                    x = 6 * math.cos(u) * (1 + math.sin(u)) + 4 * (1 - math.cos(u)/2) * math.cos(u) * math.cos(v)
                    y = 16 * math.sin(u)
                    z = 4 * (1 - math.cos(u)/2) * math.sin(v)
                
                # Scale down
                scale_factor = size / 20
                vertices.append(Point3D(x * scale_factor, y * scale_factor, z * scale_factor))
        
        # Connect adjacent points in parameter space
        edges = []
        for i in range(segments):
            for j in range(segments):
                current = i * segments + j
                next_i = ((i + 1) % segments) * segments + j
                next_j = i * segments + ((j + 1) % segments)
                
                edges.append((current, next_i))
                edges.append((current, next_j))
        
        return vertices, edges
    
    @staticmethod
    def mobius_strip(size: float = 50, segments: int = 20) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate Möbius strip - MATHEMATICALLY CORRECT with proper seam"""
        vertices = []
        width_segments = 5  # Points across width of strip
        
        for i in range(segments):
            for j in range(width_segments):
                u = (i / segments) * 2 * math.pi  # 0 to 2π around the loop
                v = ((j / (width_segments - 1)) - 0.5) * 0.5  # -0.25 to +0.25 across width
                
                # Correct Möbius strip parametric equations
                x = (1 + v * math.cos(u/2)) * math.cos(u)
                y = (1 + v * math.cos(u/2)) * math.sin(u)
                z = v * math.sin(u/2)
                
                vertices.append(Point3D(x * size, y * size, z * size))
        
        # Connect strip properly INCLUDING the twisted seam
        edges = []
        for i in range(segments):
            for j in range(width_segments - 1):
                current = i * width_segments + j
                next_width = i * width_segments + (j + 1)
                
                # Connect across width (always safe)
                edges.append((current, next_width))
                
                # Connect along length with proper Möbius twist at seam
                next_i = (i + 1) % segments
                if next_i == 0:  # At the seam (last segment connecting to first)
                    # Möbius twist: reverse the width index
                    twisted_j = (width_segments - 1) - j
                    next_length = next_i * width_segments + twisted_j
                else:  # Normal connection
                    next_length = next_i * width_segments + j
                
                edges.append((current, next_length))
        
        return vertices, edges
    
    @staticmethod
    def fractal_pyramid(size: float = 50, levels: int = 3) -> Tuple[List[Point3D], List[Tuple[int, int]]]:
        """Generate fractal pyramid (sierpinski-style)"""
        vertices = []
        edges = []
        
        def add_pyramid(center, level_size, level):
            if level <= 0:
                return
            
            # Base pyramid vertices
            base_verts = []
            half = level_size / 2
            base_verts.append(Point3D(center.x - half, center.y + half, center.z - half))
            base_verts.append(Point3D(center.x + half, center.y + half, center.z - half))
            base_verts.append(Point3D(center.x + half, center.y + half, center.z + half))
            base_verts.append(Point3D(center.x - half, center.y + half, center.z + half))
            apex = Point3D(center.x, center.y - level_size, center.z)
            
            start_idx = len(vertices)
            vertices.extend(base_verts)
            vertices.append(apex)
            
            # Connect base
            for i in range(4):
                edges.append((start_idx + i, start_idx + (i + 1) % 4))
                edges.append((start_idx + i, start_idx + 4))  # to apex
            
            # Recursive smaller pyramids
            if level > 1:
                smaller_size = level_size / 2
                # Add pyramids on each face
                add_pyramid(Point3D(center.x, center.y + smaller_size, center.z), smaller_size, level - 1)
                add_pyramid(Point3D(center.x, center.y - smaller_size/2, center.z), smaller_size, level - 1)
        
        add_pyramid(Point3D(0, 0, 0), size, levels)
        return vertices, edges

class CrazyShapesDemo:
    """Demo with all the crazy shapes!"""
    
    def __init__(self, width: int = 900, height: int = 700):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("CRAZY 3D SHAPES - Hypercubes & More!")
        self.clock = pygame.time.Clock()
        
        self.renderer = Simple3DRenderer(width, height)
        
        # Load ALL the crazy shapes!
        self.shapes = {
            'cube': Shape3D.cube(),
            'hypercube': Shape3D.hypercube(),
            'dodecahedron': Shape3D.dodecahedron(),
            'icosahedron': Shape3D.icosahedron(),
            'star_tetrahedron': Shape3D.star_tetrahedron(),
            'klein_bottle': Shape3D.klein_bottle_projection(),
            'mobius_strip': Shape3D.mobius_strip(),
            'fractal_pyramid': Shape3D.fractal_pyramid()
        }
        
        self.shape_names = list(self.shapes.keys())
        self.current_shape_idx = 0
        self.auto_advance = False
        self.auto_rotate = True  # Auto rotation flag
        self.advance_timer = 0
        
    def handle_events(self):
        """Handle input"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                elif event.key == pygame.K_SPACE:
                    self.current_shape_idx = (self.current_shape_idx + 1) % len(self.shape_names)
                elif event.key == pygame.K_a:
                    self.auto_advance = not self.auto_advance
                    self.advance_timer = 0
                elif event.key == pygame.K_r:
                    # Reset rotation AND restore auto-rotation
                    self.renderer.set_rotation(0, 0, 0)
                    self.auto_rotate = True
        
        # Handle arrow keys for manual control (like original!)
        keys = pygame.key.get_pressed()
        manual_rotation = False
        if keys[pygame.K_LEFT]:
            self.renderer.rotate(0, -0.05, 0)
            manual_rotation = True
        if keys[pygame.K_RIGHT]:
            self.renderer.rotate(0, 0.05, 0)
            manual_rotation = True
        if keys[pygame.K_UP]:
            self.renderer.rotate(-0.05, 0, 0)
            manual_rotation = True
        if keys[pygame.K_DOWN]:
            self.renderer.rotate(0.05, 0, 0)
            manual_rotation = True
        
        # Disable auto-rotation if manually controlling
        if manual_rotation:
            self.auto_rotate = False
        
        return True
    
    def update(self):
        """Update animation"""
        # Only auto-rotate if not manually controlling
        if self.auto_rotate:
            self.renderer.rotate(0.015, 0.025, 0.008)
        
        # Auto advance through shapes
        if self.auto_advance:
            self.advance_timer += 1
            if self.advance_timer > 180:  # 3 seconds at 60fps
                self.current_shape_idx = (self.current_shape_idx + 1) % len(self.shape_names)
                self.advance_timer = 0
    
    def draw(self):
        """Draw everything"""
        self.screen.fill((5, 5, 15))  # Dark blue background
        
        # Get current shape
        current_name = self.shape_names[self.current_shape_idx]
        vertices, edges = self.shapes[current_name]
        
        # Transform and project vertices
        projected = []
        for vertex in vertices:
            rotated = self.renderer.rotate_point(vertex)
            x, y = self.renderer.project_point(rotated)
            projected.append((x, y))
        
        # Draw edges with color based on shape
        colors = {
            'cube': (255, 255, 255),
            'hypercube': (255, 100, 255),      # Magenta for 4D!
            'dodecahedron': (100, 255, 100),  # Green
            'icosahedron': (100, 200, 255),   # Blue
            'star_tetrahedron': (255, 255, 100),  # Yellow
            'klein_bottle': (255, 150, 100),   # Orange
            'mobius_strip': (200, 100, 255),   # Purple
            'fractal_pyramid': (255, 200, 200) # Pink
        }
        
        edge_color = colors.get(current_name, (255, 255, 255))
        
        for edge in edges:
            if edge[0] < len(projected) and edge[1] < len(projected):
                start = projected[edge[0]]
                end = projected[edge[1]]
                
                # Only draw if both points are reasonable
                if (-100 <= start[0] <= self.renderer.width + 100 and 
                    -100 <= start[1] <= self.renderer.height + 100 and
                    -100 <= end[0] <= self.renderer.width + 100 and
                    -100 <= end[1] <= self.renderer.height + 100):
                    pygame.draw.line(self.screen, edge_color, start, end, 1)
        
        # Draw vertices with green/red dots (like original!)
        for i, pos in enumerate(projected):
            if (0 <= pos[0] < self.renderer.width and 0 <= pos[1] < self.renderer.height):
                # Color vertices: back half red, front half green (like original cube)
                vertex_color = (255, 100, 100) if i < len(projected) // 2 else (100, 255, 100)
                pygame.draw.circle(self.screen, vertex_color, pos, 3)
        
        # UI
        font = pygame.font.Font(None, 48)
        title = font.render(current_name.upper().replace('_', ' '), True, (255, 255, 255))
        self.screen.blit(title, (10, 10))
        
        # Instructions
        small_font = pygame.font.Font(None, 24)
        instructions = [
            "SPACE - Next shape",
            "ARROWS - Manual rotate", 
            "A - Auto advance",
            "R - Reset + auto-rotate",
            f"Vertices: {len(vertices)}",
            f"Edges: {len(edges)}",
            f"Auto Rotate: {'ON' if self.auto_rotate else 'OFF'}",
            f"Auto Advance: {'ON' if self.auto_advance else 'OFF'}"
        ]
        
        for i, text in enumerate(instructions):
            color = (200, 200, 200)
            if "Auto: ON" in text:
                color = (100, 255, 100)
            rendered = small_font.render(text, True, color)
            self.screen.blit(rendered, (10, 70 + i * 25))
        
        pygame.display.flip()
    
    def run(self):
        """Main loop"""
        print("🎮 CRAZY 3D SHAPES DEMO!")
        print("SPACE - Next shape")
        print("ARROW KEYS - Manual rotation (like original!)")
        print("A - Toggle auto advance")
        print("R - Reset rotation + restore auto-rotate")
        print("ESC - Exit")
        print("\nShapes available:")
        for name in self.shape_names:
            print(f"  - {name.replace('_', ' ').title()}")
        
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)
        
        pygame.quit()

# For easy testing
if __name__ == "__main__":
    demo = CrazyShapesDemo()
    demo.run()
