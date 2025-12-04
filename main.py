import tkinter as tk
from tkinter import ttk
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.patches import Rectangle, Circle
from collections import deque
import heapq
import networkx as nx
from datetime import datetime

plt.rcParams.update({
    'figure.facecolor': '#000000',
    'axes.facecolor': '#000000',
    'savefig.facecolor': '#000000',
    'text.color': '#FFFFFF',
    'axes.labelcolor': '#FFFFFF',
    'xtick.color': '#FFFFFF',
    'ytick.color': '#FFFFFF',
    'grid.color': '#333333'
})

# Problem definitions
GRAPH_COLORING_PROBLEMS = {
    "Petersen": {
        "title": "Network Router Configuration",
        "description": "Assign frequency channels to network routers where adjacent routers cannot use the same frequency to avoid interference.",
        "graph": "petersen",
        "question": "What is the minimum number of frequencies needed?"
    },
    "Complete K5": {
        "title": "Meeting Room Scheduling",
        "description": "Schedule 5 meetings where each meeting conflicts with all others. Each needs a different time slot.",
        "graph": "complete_5",
        "question": "How many time slots are required?"
    },
    "Cycle C8": {
        "title": "Circular Seating Arrangement",
        "description": "Seat 8 people around a circular table where adjacent people must have different colored name tags.",
        "graph": "cycle_8",
        "question": "What is the minimum number of tag colors needed?"
    },
    "Wheel W6": {
        "title": "Hub-and-Spoke Network",
        "description": "A central hub connects to 6 peripheral nodes. Assign channels ensuring no conflicts.",
        "graph": "wheel_6",
        "question": "Find the chromatic number of this network."
    }
}

TRAVERSAL_PROBLEMS = {
    "Problem 1": {
        "title": "Shortest Path in City Network",
        "description": "Find the shortest path from node 0 (City Hall) to all other locations considering road distances.",
        "start": 0,
        "question": "What are the shortest distances to all nodes using Dijkstra's algorithm?"
    },
    "Problem 2": {
        "title": "Web Crawler Exploration",
        "description": "Compare BFS and DFS strategies for crawling a website starting from the homepage (node 0).",
        "start": 0,
        "question": "Which algorithm finds all pages faster? What is the order of discovery?"
    },
    "Problem 3": {
        "title": "Social Network Analysis",
        "description": "Starting from user node 2, find all connected users and determine network connectivity.",
        "start": 2,
        "question": "How many steps does each algorithm take to reach all users?"
    }
}

MST_PROBLEMS = {
    "Problem 1": {
        "title": "Minimum Cost Cable Network (6 Buildings)",
        "description": "Connect 6 buildings with fiber optic cables. Edge weights represent installation costs ($1000s). Graph has 9 possible connections.",
        "question": "What is the minimum cost to connect all buildings? Which cables should be installed?"
    },
    "Problem 2": {
        "title": "Road Network Construction (7 Towns)",
        "description": "Build roads connecting 7 towns. Edge weights are road lengths in km. Graph has 11 possible roads. Find minimum total distance.",
        "question": "What is the total length of roads needed? Which roads minimize the cost?"
    }
}


class DiscreteStructuresGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Real-Time Graph Theory Algorithm Visualizer for Discrete Mathematics")
        self.root.geometry("1450x900")
        self.root.configure(bg='#000000')
        
        self.setup_styles()
        self.show_main_menu()
    
    def setup_styles(self):
        """Setup dark theme styles"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('TFrame', background='#000000')
        style.configure('TLabel', background='#000000', foreground='#00FF00', 
                       font=('Arial', 12))
        style.configure('Title.TLabel', background='#000000', foreground='#00FFFF', 
                       font=('Arial', 24, 'bold'))
    
    def clear_window(self):
        """Clear all widgets from window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_main_menu(self):
        """Display main menu with problem selection"""
        self.clear_window()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both')
        
        title_label = ttk.Label(main_frame, text="DISCRETE STRUCTURES",
                               style='Title.TLabel')
        title_label.pack(pady=30)
        
        subtitle = ttk.Label(main_frame, text="Graph Theory Algorithms - Problem Solving Demonstration",
                            font=('Arial', 16), foreground='#00FF00')
        subtitle.pack(pady=10)
        
        canvas = tk.Canvas(main_frame, width=600, height=3, bg='#000000', 
                          highlightthickness=0)
        canvas.create_line(0, 1, 600, 1, fill='#00FFFF', width=2)
        canvas.pack(pady=20)
        
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=40)
        
        problems = [
            ("PROBLEM 1: Graph Coloring\n4 Real-World Problems", self.run_graph_coloring, '#FF6B6B'),
            ("PROBLEM 2: Graph Traversal\n3 Comparison Problems (BFS/DFS/Dijkstra)", self.run_traversal, '#4ECDC4'),
            ("PROBLEM 3: Minimum Spanning Tree\n2 Optimization Problems (Kruskal)", self.run_mst, '#FFD700')
        ]
        
        for text, command, color in problems:
            btn = tk.Button(button_frame, text=text, command=command,
                          bg='#1a1a1a', fg=color, font=('Arial', 14, 'bold'),
                          width=45, height=4, relief='raised', bd=3,
                          activebackground='#2a2a2a', activeforeground=color,
                          cursor='hand2')
            btn.pack(pady=15)
            btn.bind('<Enter>', lambda e, b=btn, c=color: b.config(bg='#2a2a2a', fg=c))
            btn.bind('<Leave>', lambda e, b=btn, c=color: b.config(bg='#1a1a1a', fg=c))
        
        info = tk.Label(main_frame, text="Total: 9 Problems covering different aspects of Graph Theory",
                       bg='#000000', fg='#FFD700', font=('Arial', 11, 'italic'))
        info.pack(pady=15)
        
        footer = ttk.Label(main_frame, text="A Project for CS F222 - Discrete Structures for Computer Science by Abhishekh Verma",
                          font=('Arial', 10), foreground='#666666')
        footer.pack(side='bottom', pady=20)
    
    def create_back_button(self, parent):
        """Create back button to return to main menu"""
        back_btn = tk.Button(parent, text="← BACK TO MENU", command=self.show_main_menu,
                           bg='#1a1a1a', fg='#FF6B6B', font=('Arial', 10, 'bold'),
                           relief='raised', bd=2, cursor='hand2',
                           activebackground='#2a2a2a')
        back_btn.pack(side='bottom', pady=10)
        return back_btn
    
    def run_graph_coloring(self):
        """Run Problem 1: Graph Coloring"""
        self.clear_window()
        
        frame = tk.Frame(self.root, bg='#000000')
        frame.pack(expand=True, fill='both')
        
        title = tk.Label(frame, text="PROBLEM 1: Graph Coloring Algorithm",
                        bg='#000000', fg='#00FFFF', font=('Arial', 20, 'bold'))
        title.pack(pady=10)
        
        visualizer = GraphColoringVisualizer(frame)
        visualizer.run()
        
        self.create_back_button(frame)
    
    def run_traversal(self):
        """Run Problem 2: Graph Traversal"""
        self.clear_window()
        
        frame = tk.Frame(self.root, bg='#000000')
        frame.pack(expand=True, fill='both')
        
        title = tk.Label(frame, text="PROBLEM 2: Graph Traversal Algorithms",
                        bg='#000000', fg='#00FFFF', font=('Arial', 20, 'bold'))
        title.pack(pady=10)
        
        visualizer = GraphTraversalVisualizer(frame)
        visualizer.run()
        
        self.create_back_button(frame)
    
    def run_mst(self):
        """Run Problem 3: Minimum Spanning Tree"""
        self.clear_window()
        
        frame = tk.Frame(self.root, bg='#000000')
        frame.pack(expand=True, fill='both')
        
        title = tk.Label(frame, text="PROBLEM 3: Minimum Spanning Tree (Kruskal's Algorithm)",
                        bg='#000000', fg='#00FFFF', font=('Arial', 20, 'bold'))
        title.pack(pady=10)
        
        visualizer = MSTVisualizer(frame)
        visualizer.run()
        
        self.create_back_button(frame)


class GraphColoringVisualizer:
    def __init__(self, parent):
        self.parent = parent
        self.colors_list = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', 
                           '#98D8C8', '#F7DC6F', '#BB8FCE', '#85C1E2']
        self.current_frame = 0
        self.is_playing = True
        self.speed = 1000
        self.graph_var = tk.StringVar(value="Petersen")
        self.current_problem = "Petersen"
        
    def greedy_coloring_algorithm(self, G):
        """Greedy graph coloring algorithm"""
        color_map = {}
        steps = []
        
        for node in G.nodes():
            neighbor_colors = {color_map[neighbor] 
                             for neighbor in G.neighbors(node) 
                             if neighbor in color_map}
            
            for color_idx in range(len(G.nodes())):
                if color_idx not in neighbor_colors:
                    color_map[node] = color_idx
                    steps.append((node, color_idx, dict(color_map)))
                    break
                    
        return color_map, steps
    
    def show_problem_statement(self):
        """Display problem statement"""
        problem = GRAPH_COLORING_PROBLEMS[self.current_problem]
        
        problem_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        problem_frame.pack(side='top', fill='x', pady=5, padx=5)
        
        title_label = tk.Label(problem_frame, text=f"📋 PROBLEM: {problem['title']}", 
                              bg='#1a1a1a', fg='#FFD700', 
                              font=('Arial', 12, 'bold'))
        title_label.pack(anchor='w', padx=10, pady=5)
        
        desc_label = tk.Label(problem_frame, text=problem['description'], 
                             bg='#1a1a1a', fg='#00FF00', 
                             font=('Arial', 10), wraplength=1400, justify='left')
        desc_label.pack(anchor='w', padx=10, pady=2)
        
        question_label = tk.Label(problem_frame, text=f"❓ {problem['question']}", 
                                 bg='#1a1a1a', fg='#4ECDC4', 
                                 font=('Arial', 10, 'italic'))
        question_label.pack(anchor='w', padx=10, pady=5)
    
    def show_solution_summary(self, chromatic_number, color_map):
        """Display solution summary"""
        solution_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        solution_frame.pack(side='top', fill='x', pady=5, padx=5)
        
        solution_text = f"✅ SOLUTION: Chromatic Number = {chromatic_number} | "
        solution_text += f"Colors Used: {chromatic_number} | "
        solution_text += f"Nodes Colored: {len(color_map)}"
        
        solution_label = tk.Label(solution_frame, text=solution_text, 
                                 bg='#1a1a1a', fg='#00FF00', 
                                 font=('Arial', 11, 'bold'))
        solution_label.pack(padx=10, pady=8)
        
        export_btn = tk.Button(solution_frame, text="💾 EXPORT SOLUTION", 
                              command=lambda: self.export_solution(chromatic_number, color_map),
                              bg='#2a2a2a', fg='#FFD700', 
                              font=('Arial', 9, 'bold'),
                              cursor='hand2')
        export_btn.pack(side='right', padx=10)
    
    def export_solution(self, chromatic_number, color_map):
        """Export solution to text file"""
        problem = GRAPH_COLORING_PROBLEMS[self.current_problem]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"graph_coloring_solution_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("="*60 + "\n")
            f.write("DISCRETE STRUCTURES - GRAPH COLORING PROBLEM SOLUTION\n")
            f.write("="*60 + "\n\n")
            f.write(f"Problem: {problem['title']}\n")
            f.write(f"Description: {problem['description']}\n")
            f.write(f"Question: {problem['question']}\n\n")
            f.write("-"*60 + "\n")
            f.write("SOLUTION:\n")
            f.write("-"*60 + "\n")
            f.write(f"Chromatic Number: {chromatic_number}\n")
            f.write(f"Number of Colors Used: {chromatic_number}\n")
            f.write(f"Total Nodes: {len(color_map)}\n\n")
            f.write("Color Assignment:\n")
            for node, color in sorted(color_map.items()):
                f.write(f"  Node {node}: Color {color}\n")
            f.write("\n" + "="*60 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        confirm = tk.Toplevel(self.parent)
        confirm.title("Solution Exported")
        confirm.geometry("400x150")
        confirm.configure(bg='#000000')
        tk.Label(confirm, text=f"✅ Solution exported to:\n{filename}", 
                bg='#000000', fg='#00FF00', font=('Arial', 11)).pack(expand=True)
        tk.Button(confirm, text="OK", command=confirm.destroy, 
                 bg='#2a2a2a', fg='#00FF00', font=('Arial', 10, 'bold')).pack(pady=10)
    
    def create_controls(self):
        """Create control panel"""
        control_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        control_frame.pack(side='bottom', fill='x', pady=5, padx=5)
        
        self.play_btn = tk.Button(control_frame, text="⏸ PAUSE", 
                                  command=self.toggle_play,
                                  bg='#2a2a2a', fg='#00FF00', 
                                  font=('Arial', 11, 'bold'),
                                  width=12, cursor='hand2')
        self.play_btn.pack(side='left', padx=5, pady=5)
        
        reset_btn = tk.Button(control_frame, text="⟲ RESET", 
                             command=self.reset_animation,
                             bg='#2a2a2a', fg='#FFD700', 
                             font=('Arial', 11, 'bold'),
                             width=12, cursor='hand2')
        reset_btn.pack(side='left', padx=5)
        
        prev_btn = tk.Button(control_frame, text="◀ PREV", 
                            command=self.prev_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        prev_btn.pack(side='left', padx=5)
        
        next_btn = tk.Button(control_frame, text="NEXT ▶", 
                            command=self.next_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        next_btn.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="Speed:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        self.speed_var = tk.IntVar(value=1000)
        speed_scale = tk.Scale(control_frame, from_=200, to=3000, 
                              orient='horizontal', variable=self.speed_var,
                              command=self.update_speed,
                              bg='#2a2a2a', fg='#00FF00', 
                              highlightthickness=0, length=200,
                              troughcolor='#0a0a0a')
        speed_scale.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="ms", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10)).pack(side='left')
        
        tk.Label(control_frame, text="Select Problem:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        graph_options = list(GRAPH_COLORING_PROBLEMS.keys())
        graph_menu = tk.OptionMenu(control_frame, self.graph_var, 
                                   *graph_options, command=self.change_graph)
        graph_menu.config(bg='#2a2a2a', fg='#00FF00', 
                         font=('Arial', 10, 'bold'),
                         highlightthickness=0, width=15)
        graph_menu.pack(side='left', padx=5)
        
    def toggle_play(self):
        self.is_playing = not self.is_playing
        if self.is_playing:
            self.play_btn.config(text="⏸ PAUSE")
            self.anim.event_source.start()
        else:
            self.play_btn.config(text="▶ PLAY")
            self.anim.event_source.stop()
    
    def reset_animation(self):
        self.current_frame = 0
        self.anim.frame_seq = self.anim.new_frame_seq()
    
    def prev_step(self):
        if self.current_frame > 0:
            self.current_frame -= 1
            self.anim.frame_seq = iter([self.current_frame])
            if not self.is_playing:
                self.anim._step()
    
    def next_step(self):
        if self.current_frame < len(self.steps) - 1:
            self.current_frame += 1
            self.anim.frame_seq = iter([self.current_frame])
            if not self.is_playing:
                self.anim._step()
    
    def update_speed(self, value):
        self.speed = int(value)
        self.anim.event_source.interval = self.speed
    
    def change_graph(self, selection):
        self.current_problem = selection
        self.run()
    
    def get_graph(self):
        """Get graph based on selection"""
        graph_type = self.graph_var.get()
        if graph_type == "Petersen":
            return nx.petersen_graph()
        elif graph_type == "Complete K5":
            return nx.complete_graph(5)
        elif graph_type == "Cycle C8":
            return nx.cycle_graph(8)
        elif graph_type == "Wheel W6":
            return nx.wheel_graph(7)
        return nx.petersen_graph()
    
    def run(self):
        """Run the visualization"""
        for widget in self.parent.winfo_children():
            if isinstance(widget, (tk.Canvas, tk.Frame)):
                widget.destroy()
        
        self.show_problem_statement()
        
        G = self.get_graph()
        pos = nx.spring_layout(G, seed=42)
        
        color_map, self.steps = self.greedy_coloring_algorithm(G)
        chromatic_number = max(color_map.values()) + 1
        
        self.show_solution_summary(chromatic_number, color_map)
        
        self.fig = plt.figure(figsize=(14, 6))
        self.fig.patch.set_facecolor('#000000')
        
        gs = self.fig.add_gridspec(1, 2, wspace=0.3)
        self.ax1 = self.fig.add_subplot(gs[0, 0])
        self.ax2 = self.fig.add_subplot(gs[0, 1])
        
        self.ax1.set_facecolor('#000000')
        self.ax2.set_facecolor('#000000')
        
        def animate(frame):
            self.current_frame = frame % len(self.steps)
            frame = self.current_frame
            
            self.ax1.clear()
            self.ax2.clear()
            self.ax1.set_facecolor('#000000')
            self.ax2.set_facecolor('#000000')
            
            if frame < len(self.steps):
                current_node, current_color, color_state = self.steps[frame]
                
                node_colors = ['#2a2a2a'] * len(G.nodes())
                for node, color_idx in color_state.items():
                    node_colors[node] = self.colors_list[color_idx]
                
                nx.draw(G, pos, node_color=node_colors, 
                       node_size=1200, with_labels=True,
                       font_size=16, font_weight='bold', font_color='#ffffff',
                       edge_color='#666666', width=3, ax=self.ax1)
                
                current_pos = pos[current_node]
                for radius, alpha in [(0.16, 0.3), (0.14, 0.5), (0.12, 0.7)]:
                    circle = Circle(current_pos, radius, color='#FFD700', 
                                  fill=False, linewidth=3, alpha=alpha)
                    self.ax1.add_patch(circle)
                
                self.ax1.set_title(f'Step {frame+1}/{len(self.steps)} - Coloring Node {current_node}', 
                                 fontsize=16, fontweight='bold', color='#00FFFF', pad=20)
                self.ax1.axis('off')
                
                chromatic_num = max(color_state.values()) + 1
                
                info_text = '╔═══════════════════════════╗\n'
                info_text += f'║  CHROMATIC NUMBER: {chromatic_num}     ║\n'
                info_text += f'║  CURRENT NODE: {current_node}           ║\n'
                info_text += f'║  COLOR USED: {current_color}             ║\n'
                info_text += '╚═══════════════════════════╝\n\n'
                info_text += 'COLOR ASSIGNMENTS:\n\n'
                
                for node, color_idx in sorted(color_state.items()):
                    info_text += f'  ● Node {node}: Color {color_idx}\n'
                
                self.ax2.text(0.1, 0.95, info_text, fontsize=12,
                            verticalalignment='top', fontfamily='monospace',
                            color='#00FF00', transform=self.ax2.transAxes)
                
                y_start = 0.45
                for i, (node, color_idx) in enumerate(sorted(color_state.items())):
                    y_pos = y_start - i * 0.045
                    rect = Rectangle((0.08, y_pos - 0.015), 0.035, 0.035,
                                    facecolor=self.colors_list[color_idx],
                                    transform=self.ax2.transAxes, 
                                    edgecolor='#ffffff', linewidth=1.5)
                    self.ax2.add_patch(rect)
                
                self.ax2.axis('off')
        
        self.anim = animation.FuncAnimation(self.fig, animate, frames=len(self.steps),
                                           interval=self.speed, repeat=True, blit=False)
        
        canvas_widget = FigureCanvasTkAgg(self.fig, master=self.parent)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().configure(bg='#000000', highlightthickness=0)
        canvas_widget.get_tk_widget().pack(expand=True, fill='both', padx=5, pady=5)
        
        self.create_controls()


class GraphTraversalVisualizer:
    def __init__(self, parent):
        self.parent = parent
        self.current_frame = 0
        self.is_playing = True
        self.speed = 800
        self.start_var = tk.IntVar(value=0)
        self.problem_var = tk.StringVar(value="Problem 1")
        
    def bfs_with_steps(self, G, start):
        """BFS - visits level by level (BREADTH first)"""
        visited = set()
        queue = deque([start])
        steps = []
        order = []
        
        while queue:
            node = queue.popleft()
            if node not in visited:
                visited.add(node)
                order.append(node)
                steps.append(('visit', node, list(visited), list(order)))
                
                for neighbor in sorted(G.neighbors(node)):
                    if neighbor not in visited and neighbor not in queue:
                        queue.append(neighbor)
        
        return steps
    
    def dfs_with_steps(self, G, start):
        """DFS - goes deep first (DEPTH first)"""
        visited = set()
        stack = [start]
        steps = []
        order = []
        
        while stack:
            node = stack.pop()
            if node not in visited:
                visited.add(node)
                order.append(node)
                steps.append(('visit', node, list(visited), list(order)))
                
                for neighbor in sorted(G.neighbors(node), reverse=True):
                    if neighbor not in visited and neighbor not in stack:
                        stack.append(neighbor)
        
        return steps
    
    def dijkstra_with_steps(self, G, start):
        """Dijkstra - visits by SHORTEST DISTANCE"""
        distances = {node: float('inf') for node in G.nodes()}
        distances[start] = 0
        visited = set()
        pq = [(0, start)]
        steps = []
        order = []
        
        while pq:
            current_dist, node = heapq.heappop(pq)
            
            if node in visited:
                continue
                
            visited.add(node)
            order.append(node)
            steps.append(('visit', node, list(visited), dict(distances), list(order)))
            
            for neighbor in G.neighbors(node):
                if neighbor not in visited:
                    weight = G[node][neighbor].get('weight', 1)
                    distance = current_dist + weight
                    
                    if distance < distances[neighbor]:
                        distances[neighbor] = distance
                        heapq.heappush(pq, (distance, neighbor))
        
        return steps
    
    def show_problem_statement(self):
        """Display problem statement"""
        problem_key = self.problem_var.get()
        problem = TRAVERSAL_PROBLEMS[problem_key]
        
        problem_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        problem_frame.pack(side='top', fill='x', pady=5, padx=5)
        
        title_label = tk.Label(problem_frame, text=f"📋 {problem['title']}", 
                              bg='#1a1a1a', fg='#FFD700', 
                              font=('Arial', 12, 'bold'))
        title_label.pack(anchor='w', padx=10, pady=5)
        
        desc_label = tk.Label(problem_frame, text=problem['description'], 
                             bg='#1a1a1a', fg='#00FF00', 
                             font=('Arial', 10), wraplength=1400, justify='left')
        desc_label.pack(anchor='w', padx=10, pady=2)
        
        question_label = tk.Label(problem_frame, text=f"❓ {problem['question']}", 
                                 bg='#1a1a1a', fg='#4ECDC4', 
                                 font=('Arial', 10, 'italic'))
        question_label.pack(anchor='w', padx=10, pady=5)
        
        diff_label = tk.Label(problem_frame, 
                             text="🔍 KEY: BFS=Level-by-level (Breadth) | DFS=Deep-first (Depth) | Dijkstra=Shortest distance", 
                             bg='#1a1a1a', fg='#FFD700', 
                             font=('Arial', 9, 'bold'))
        diff_label.pack(anchor='w', padx=10, pady=5)
    
    def create_controls(self):
        """Create control panel"""
        control_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        control_frame.pack(side='bottom', fill='x', pady=5, padx=5)
        
        self.play_btn = tk.Button(control_frame, text="⏸ PAUSE", 
                                  command=self.toggle_play,
                                  bg='#2a2a2a', fg='#00FF00', 
                                  font=('Arial', 11, 'bold'),
                                  width=12, cursor='hand2')
        self.play_btn.pack(side='left', padx=5, pady=5)
        
        reset_btn = tk.Button(control_frame, text="⟲ RESET", 
                             command=self.reset_animation,
                             bg='#2a2a2a', fg='#FFD700', 
                             font=('Arial', 11, 'bold'),
                             width=12, cursor='hand2')
        reset_btn.pack(side='left', padx=5)
        
        prev_btn = tk.Button(control_frame, text="◀ PREV", 
                            command=self.prev_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        prev_btn.pack(side='left', padx=5)
        
        next_btn = tk.Button(control_frame, text="NEXT ▶", 
                            command=self.next_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        next_btn.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="Speed:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        self.speed_var = tk.IntVar(value=800)
        speed_scale = tk.Scale(control_frame, from_=200, to=2000, 
                              orient='horizontal', variable=self.speed_var,
                              command=self.update_speed,
                              bg='#2a2a2a', fg='#00FF00', 
                              highlightthickness=0, length=150,
                              troughcolor='#0a0a0a')
        speed_scale.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="ms", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10)).pack(side='left')
        
        tk.Label(control_frame, text="Problem:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        problem_options = list(TRAVERSAL_PROBLEMS.keys())
        problem_menu = tk.OptionMenu(control_frame, self.problem_var, 
                                     *problem_options, command=self.change_problem)
        problem_menu.config(bg='#2a2a2a', fg='#00FF00', 
                           font=('Arial', 10, 'bold'),
                           highlightthickness=0, width=12)
        problem_menu.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="Start:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        start_spin = tk.Spinbox(control_frame, from_=0, to=5, 
                               textvariable=self.start_var,
                               command=self.change_start,
                               bg='#2a2a2a', fg='#00FF00', 
                               font=('Arial', 10, 'bold'),
                               width=5, buttonbackground='#2a2a2a')
        start_spin.pack(side='left', padx=5)
    
    def toggle_play(self):
        self.is_playing = not self.is_playing
        if self.is_playing:
            self.play_btn.config(text="⏸ PAUSE")
            self.anim.event_source.start()
        else:
            self.play_btn.config(text="▶ PLAY")
            self.anim.event_source.stop()
    
    def reset_animation(self):
        self.current_frame = 0
        self.anim.frame_seq = self.anim.new_frame_seq()
    
    def prev_step(self):
        if self.current_frame > 0:
            self.current_frame -= 1
            if not self.is_playing:
                self.anim._step()
    
    def next_step(self):
        if self.current_frame < self.max_steps - 1:
            self.current_frame += 1
            if not self.is_playing:
                self.anim._step()
    
    def update_speed(self, value):
        self.speed = int(value)
        self.anim.event_source.interval = self.speed
    
    def change_start(self):
        problem_key = self.problem_var.get()
        self.start_var.set(TRAVERSAL_PROBLEMS[problem_key]['start'])
        self.run()
    
    def change_problem(self, selection):
        problem = TRAVERSAL_PROBLEMS[selection]
        self.start_var.set(problem['start'])
        self.run()
    
    def run(self):
        """Run the visualization with CLEAR DIFFERENCES"""
        for widget in self.parent.winfo_children():
            if isinstance(widget, (tk.Canvas, tk.Frame)):
                widget.destroy()
        
        self.show_problem_statement()
        
        G = nx.Graph()
        edges = [(0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2), 
                 (2, 3, 4), (3, 4, 2), (4, 5, 6), (2, 5, 5), (1, 4, 3)]
        G.add_weighted_edges_from(edges)
        pos = nx.spring_layout(G, seed=42)
        
        start_node = self.start_var.get()
        bfs_steps = self.bfs_with_steps(G, start_node)
        dfs_steps = self.dfs_with_steps(G, start_node)
        dijkstra_steps = self.dijkstra_with_steps(G, start_node)
        
        self.max_steps = max(len(bfs_steps), len(dfs_steps), len(dijkstra_steps))
        
        self.bfs_steps = bfs_steps
        self.dfs_steps = dfs_steps
        self.dijkstra_steps = dijkstra_steps
        
        self.fig = plt.figure(figsize=(18, 5.5))
        self.fig.patch.set_facecolor('#000000')
        
        gs = self.fig.add_gridspec(1, 3, wspace=0.25)
        self.axes = [
            self.fig.add_subplot(gs[0, 0]),
            self.fig.add_subplot(gs[0, 1]),
            self.fig.add_subplot(gs[0, 2])
        ]
        
        for ax in self.axes:
            ax.set_facecolor('#000000')
        
        def animate(frame):
            self.current_frame = frame % self.max_steps
            frame = self.current_frame
            
            for ax in self.axes:
                ax.clear()
                ax.set_facecolor('#000000')
                ax.axis('off')
            
            # BFS
            if frame < len(bfs_steps):
                _, node, visited, order = bfs_steps[frame]
                node_colors = ['#2a2a2a' for _ in G.nodes()]
                
                for i, n in enumerate(order[:-1]):
                    intensity = 0.3 + (i / len(order)) * 0.7
                    node_colors[n] = '#FF6B6B'
                
                node_colors[node] = '#00FF00'
                
                nx.draw(G, pos, node_color=node_colors, with_labels=True,
                       node_size=1000, font_size=14, font_weight='bold',
                       font_color='#ffffff', ax=self.axes[0], edge_color='#666666',
                       width=3)
                
                order_text = ' → '.join(map(str, order))
                self.axes[0].set_title(f'BFS (Level-by-Level)\nOrder: {order_text}',
                                      fontsize=13, fontweight='bold', color='#FF6B6B', pad=15)
            
            # DFS
            if frame < len(dfs_steps):
                _, node, visited, order = dfs_steps[frame]
                node_colors = ['#2a2a2a' for _ in G.nodes()]
                
                for i, n in enumerate(order[:-1]):
                    intensity = 0.3 + (i / len(order)) * 0.7
                    node_colors[n] = '#4ECDC4'
                
                node_colors[node] = '#00FF00'
                
                nx.draw(G, pos, node_color=node_colors, with_labels=True,
                       node_size=1000, font_size=14, font_weight='bold',
                       font_color='#ffffff', ax=self.axes[1], edge_color='#666666',
                       width=3)
                
                order_text = ' → '.join(map(str, order))
                self.axes[1].set_title(f'DFS (Deep-First)\nOrder: {order_text}',
                                      fontsize=13, fontweight='bold', color='#4ECDC4', pad=15)
            
            # Dijkstra
            if frame < len(dijkstra_steps):
                _, node, visited, distances, order = dijkstra_steps[frame]
                node_colors = ['#2a2a2a' for _ in G.nodes()]
                
                for i, n in enumerate(order[:-1]):
                    intensity = 0.3 + (i / len(order)) * 0.7
                    node_colors[n] = '#FFD700'
                
                node_colors[node] = '#00FF00'
                
                nx.draw(G, pos, node_color=node_colors, with_labels=False,
                       node_size=1000, font_size=14, font_weight='bold',
                       font_color='#ffffff', ax=self.axes[2], edge_color='#666666',
                       width=3)
                
                labels = {}
                for n in G.nodes():
                    if distances[n] != float('inf'):
                        labels[n] = f"{n}\n({distances[n]:.0f})"
                    else:
                        labels[n] = f"{n}\n(∞)"
                
                nx.draw_networkx_labels(G, pos, labels, font_size=11, 
                                       font_color='#ffffff', ax=self.axes[2],
                                       font_weight='bold')
                
                order_text = ' → '.join(map(str, order))
                self.axes[2].set_title(f'Dijkstra (Shortest Distance)\nOrder: {order_text}',
                                      fontsize=13, fontweight='bold', color='#FFD700', pad=15)
        
        self.anim = animation.FuncAnimation(self.fig, animate, frames=self.max_steps,
                                           interval=self.speed, repeat=True, blit=False)
        
        canvas_widget = FigureCanvasTkAgg(self.fig, master=self.parent)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().configure(bg='#000000', highlightthickness=0)
        canvas_widget.get_tk_widget().pack(expand=True, fill='both', padx=5, pady=5)
        
        self.create_controls()


class MSTVisualizer:
    def __init__(self, parent):
        self.parent = parent
        self.current_frame = 0
        self.is_playing = True
        self.speed = 1500
        self.problem_var = tk.StringVar(value="Problem 1")
    
    def get_graph_for_problem(self):
        """Return DIFFERENT graph based on selected problem"""
        problem_key = self.problem_var.get()
        
        if problem_key == "Problem 1":
            # Cable Network - 6 nodes, 9 edges
            # Solution: MST weight = 11
            G = nx.Graph()
            edges = [(0, 1, 4), (0, 2, 3), (1, 2, 1), (1, 3, 2), 
                     (2, 3, 4), (2, 4, 5), (3, 4, 6), (3, 5, 3), (4, 5, 2)]
            G.add_weighted_edges_from(edges)
            return G
        
        else:  # Problem 2
            # Road Network - 7 nodes, 11 edges  
            # Solution: MST weight = 22 (DIFFERENT!)
            G = nx.Graph()
            edges = [(0, 1, 7), (0, 2, 8), (1, 2, 11), (1, 3, 2), 
                     (2, 3, 6), (2, 5, 9), (3, 4, 3), (3, 5, 10), 
                     (4, 5, 4), (4, 6, 5), (5, 6, 1)]
            G.add_weighted_edges_from(edges)
            return G
        
    def kruskal_with_steps(self, G):
        edges = [(u, v, G[u][v]['weight']) for u, v in G.edges()]
        edges.sort(key=lambda x: x[2])
        
        parent = {node: node for node in G.nodes()}
        
        def find(node):
            if parent[node] != node:
                parent[node] = find(parent[node])
            return parent[node]
        
        def union(u, v):
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                return False
            parent[root_u] = root_v
            return True
        
        mst_edges = []
        steps = []
        total_weight = 0
        
        for u, v, weight in edges:
            if union(u, v):
                mst_edges.append((u, v, weight))
                total_weight += weight
                steps.append(('add', u, v, weight, list(mst_edges), total_weight))
            else:
                steps.append(('reject', u, v, weight, list(mst_edges), total_weight))
        
        return mst_edges, steps, total_weight
    
    def show_problem_statement(self):
        problem_key = self.problem_var.get()
        problem = MST_PROBLEMS[problem_key]
        
        problem_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        problem_frame.pack(side='top', fill='x', pady=5, padx=5)
        
        title_label = tk.Label(problem_frame, text=f"📋 {problem['title']}", 
                              bg='#1a1a1a', fg='#FFD700', 
                              font=('Arial', 12, 'bold'))
        title_label.pack(anchor='w', padx=10, pady=5)
        
        desc_label = tk.Label(problem_frame, text=problem['description'], 
                             bg='#1a1a1a', fg='#00FF00', 
                             font=('Arial', 10), wraplength=1400, justify='left')
        desc_label.pack(anchor='w', padx=10, pady=2)
        
        question_label = tk.Label(problem_frame, text=f"❓ {problem['question']}", 
                                 bg='#1a1a1a', fg='#4ECDC4', 
                                 font=('Arial', 10, 'italic'))
        question_label.pack(anchor='w', padx=10, pady=5)
    
    def show_solution_summary(self, mst_edges, total_weight):
        solution_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        solution_frame.pack(side='top', fill='x', pady=5, padx=5)
        
        solution_text = f"✅ SOLUTION: Minimum Weight = {total_weight} | "
        solution_text += f"Edges in MST: {len(mst_edges)} | "
        solution_text += f"Total Savings: Optimized"
        
        solution_label = tk.Label(solution_frame, text=solution_text, 
                                 bg='#1a1a1a', fg='#00FF00', 
                                 font=('Arial', 11, 'bold'))
        solution_label.pack(padx=10, pady=8)
    
    def create_controls(self):
        control_frame = tk.Frame(self.parent, bg='#1a1a1a', relief='raised', bd=2)
        control_frame.pack(side='bottom', fill='x', pady=5, padx=5)
        
        self.play_btn = tk.Button(control_frame, text="⏸ PAUSE", 
                                  command=self.toggle_play,
                                  bg='#2a2a2a', fg='#00FF00', 
                                  font=('Arial', 11, 'bold'),
                                  width=12, cursor='hand2')
        self.play_btn.pack(side='left', padx=5, pady=5)
        
        reset_btn = tk.Button(control_frame, text="⟲ RESET", 
                             command=self.reset_animation,
                             bg='#2a2a2a', fg='#FFD700', 
                             font=('Arial', 11, 'bold'),
                             width=12, cursor='hand2')
        reset_btn.pack(side='left', padx=5)
        
        prev_btn = tk.Button(control_frame, text="◀ PREV", 
                            command=self.prev_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        prev_btn.pack(side='left', padx=5)
        
        next_btn = tk.Button(control_frame, text="NEXT ▶", 
                            command=self.next_step,
                            bg='#2a2a2a', fg='#4ECDC4', 
                            font=('Arial', 11, 'bold'),
                            width=12, cursor='hand2')
        next_btn.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="Speed:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        self.speed_var = tk.IntVar(value=1500)
        speed_scale = tk.Scale(control_frame, from_=500, to=3000, 
                              orient='horizontal', variable=self.speed_var,
                              command=self.update_speed,
                              bg='#2a2a2a', fg='#00FF00', 
                              highlightthickness=0, length=200,
                              troughcolor='#0a0a0a')
        speed_scale.pack(side='left', padx=5)
        
        tk.Label(control_frame, text="ms", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10)).pack(side='left')
        
        tk.Label(control_frame, text="Select Problem:", bg='#1a1a1a', 
                fg='#00FF00', font=('Arial', 10, 'bold')).pack(side='left', padx=10)
        
        problem_options = list(MST_PROBLEMS.keys())
        problem_menu = tk.OptionMenu(control_frame, self.problem_var, 
                                     *problem_options, command=self.change_problem)
        problem_menu.config(bg='#2a2a2a', fg='#00FF00', 
                           font=('Arial', 10, 'bold'),
                           highlightthickness=0, width=12)
        problem_menu.pack(side='left', padx=5)
    
    def toggle_play(self):
        self.is_playing = not self.is_playing
        if self.is_playing:
            self.play_btn.config(text="⏸ PAUSE")
            self.anim.event_source.start()
        else:
            self.play_btn.config(text="▶ PLAY")
            self.anim.event_source.stop()
    
    def reset_animation(self):
        self.current_frame = 0
        self.anim.frame_seq = self.anim.new_frame_seq()
    
    def prev_step(self):
        if self.current_frame > 0:
            self.current_frame -= 1
            if not self.is_playing:
                self.anim._step()
    
    def next_step(self):
        if self.current_frame < len(self.steps) - 1:
            self.current_frame += 1
            if not self.is_playing:
                self.anim._step()
    
    def update_speed(self, value):
        self.speed = int(value)
        self.anim.event_source.interval = self.speed
    
    def change_problem(self, selection):
        self.run()
    
    def run(self):
        for widget in self.parent.winfo_children():
            if isinstance(widget, (tk.Canvas, tk.Frame)):
                widget.destroy()
        
        self.show_problem_statement()
        
        G = self.get_graph_for_problem()
        pos = nx.spring_layout(G, seed=42)
        
        mst_edges, self.steps, total_weight = self.kruskal_with_steps(G)
        
        self.show_solution_summary(mst_edges, total_weight)
        
        self.fig = plt.figure(figsize=(14, 5.5))
        self.fig.patch.set_facecolor('#000000')
        
        gs = self.fig.add_gridspec(1, 2, wspace=0.3)
        self.ax1 = self.fig.add_subplot(gs[0, 0])
        self.ax2 = self.fig.add_subplot(gs[0, 1])
        
        self.ax1.set_facecolor('#000000')
        self.ax2.set_facecolor('#000000')
        
        def animate(frame):
            self.current_frame = frame % len(self.steps)
            frame = self.current_frame
            
            self.ax1.clear()
            self.ax2.clear()
            self.ax1.set_facecolor('#000000')
            self.ax2.set_facecolor('#000000')
            
            if frame < len(self.steps):
                action, u, v, weight, current_mst, current_weight = self.steps[frame]
                
                nx.draw(G, pos, node_color='#4ECDC4', node_size=1200,
                       with_labels=True, font_size=16, font_weight='bold',
                       font_color='#000000', edge_color='#666666', width=3, 
                       ax=self.ax1)
                
                edge_labels = nx.get_edge_attributes(G, 'weight')
                nx.draw_networkx_edge_labels(G, pos, edge_labels, 
                                            font_size=12, font_color='#ffffff',
                                            ax=self.ax1, bbox=dict(boxstyle='round,pad=0.3', 
                                            facecolor='#1a1a1a', edgecolor='none'))
                
                mst_edge_list = [(e[0], e[1]) for e in current_mst]
                nx.draw_networkx_edges(G, pos, mst_edge_list, 
                                      edge_color='#00FF00', width=7, ax=self.ax1)
                
                edge_color = '#00FF00' if action == 'add' else '#FF0000'
                nx.draw_networkx_edges(G, pos, [(u, v)], 
                                      edge_color=edge_color, 
                                      width=8, style='dashed', ax=self.ax1)
                
                status = "✓ ADDED" if action == 'add' else "✗ REJECTED (cycle)"
                title = f"Step {frame+1}/{len(self.steps)}: Edge ({u},{v}) w={weight} - {status}"
                self.ax1.set_title(title, fontsize=14, fontweight='bold', 
                                 color='#00FFFF', pad=15)
                self.ax1.axis('off')
                
                info_text = '╔═══════════════════════════╗\n'
                info_text += f'║  MST TOTAL WEIGHT: {current_weight}     ║\n'
                info_text += f'║  EDGES IN MST: {len(current_mst)}/{G.number_of_nodes()-1}      ║\n'
                info_text += '╚═══════════════════════════╝\n\n'
                info_text += 'MST EDGES:\n\n'
                
                for e_u, e_v, e_w in current_mst:
                    info_text += f'  ✓ ({e_u},{e_v}) weight: {e_w}\n'
                
                self.ax2.text(0.1, 0.95, info_text, fontsize=12,
                            verticalalignment='top', fontfamily='monospace',
                            color='#00FF00', transform=self.ax2.transAxes)
                
                self.ax2.axis('off')
        
        self.anim = animation.FuncAnimation(self.fig, animate, frames=len(self.steps),
                                           interval=self.speed, repeat=True, blit=False)
        
        canvas_widget = FigureCanvasTkAgg(self.fig, master=self.parent)
        canvas_widget.draw()
        canvas_widget.get_tk_widget().configure(bg='#000000', highlightthickness=0)
        canvas_widget.get_tk_widget().pack(expand=True, fill='both', padx=5, pady=5)
        
        self.create_controls()


def main():
    root = tk.Tk()
    app = DiscreteStructuresGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
