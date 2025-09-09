




import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
from matplotlib.lines import Line2D
import re



class Displayer:
    def __init__(self, display_time=10):
        self.display_time = display_time
        self.max_figures = 8
        self.solutions = []
    
    def add_solution(self, assignments):
        """Add a solution (assignments from Z3) to the list"""
        if assignments is not None:
            self.solutions.append(assignments)
    
    def _organize_params_by_object(self):
        """Process all collected solutions into display format"""
        val4diags = []
        for solution in self.solutions:
            val4diag = {}
            for assignment in solution:
                pattern = re.compile(r'(\w+)\((\w+)\)=([\d.]+)')
                matches = pattern.findall(assignment)
                for param, obj_name, value in matches:
                    if obj_name not in val4diag.keys():
                        val4diag[obj_name] = {}
                    val4diag[obj_name][param] = float(value)
            val4diags.append(val4diag)
        return val4diags
    
    def _calculate_grid_size(self, number_of_diagrams):
        """Calculate the grid size based on number of diagrams."""
        # it returns the number of rows and columns
        if number_of_diagrams <= 2:
            return 1, min(2, number_of_diagrams) 
        elif number_of_diagrams <= 4:
            return 2, 2
        elif number_of_diagrams <= 6:
            return 2, 3
        else:  # 7-8 diagrams
            return 2, 4
    
    def _get_subplot_size(self, number_of_diagrams):
        """Calculate subplot size based on number of diagrams."""
        if number_of_diagrams == 1:
            return 6.0    # Single plot
        elif number_of_diagrams == 2:
            return 5.0    # Two plots
        elif number_of_diagrams <= 4:
            return 4.0    # 3-4 plots
        else:
            return 4.0    # 5+ plots
    
    def _setup_subplot(self, ax, index, xlim, ylim):
        """Setup a single subplot with proper settings."""
        ax.set_aspect('equal')
        #plt.axis('equal')
        ax.grid(True)
        ax.set_xlim(-1, xlim + 1)
        ax.set_ylim(-1, ylim + 1)
        ax.set_title(f'diagram {index + 1}')
        # plt.xlabel('X coordinate')
        # plt.ylabel('Y coordinate')

    def display(self, xlim, ylim, objs):   
        if len(self.solutions) > 0:   
            val4diags = self._organize_params_by_object()
            number_of_diagrams = min(len(val4diags), self.max_figures)  # determines how many diagrams to process
            # Calculate grid dimensions
            rows, cols = self._calculate_grid_size(number_of_diagrams)

            # Get appropriate subplot size 
            subplot_size = self._get_subplot_size(number_of_diagrams)

            # Create figure with calculated dimensions
            fig = plt.figure(figsize=(subplot_size * cols, subplot_size * rows))

            # Create and populate each subplot
            for idx, val4diag in enumerate(val4diags[:number_of_diagrams]): 
                
                ax = fig.add_subplot(rows, cols, idx + 1) # each ax = one sol. idx = index AND place in grid
                self._setup_subplot(ax, idx, xlim, ylim)
                #print(val4diag)                #out: {'a': {'x': '0', 'y': '0'}, 
                #                                      'b': {'x': '0.5', 'y': '0'}, 
                #                                      'c': {'x': '0.5', 'y': '0', 'r': '2'}}

                point_data = {obj: val4diag[obj] for obj in objs.get('point',[])}
                if point_data : self._draw_points(ax, point_data)
                
                # Draw circles
                circ_data = {obj: val4diag[obj] for obj in objs.get('circ', [])}
                if circ_data : self._draw_circles(ax, circ_data)
                
                # Draw rects
                rect_data = {obj: val4diag[obj] for obj in objs.get('rect', [])}
                if rect_data : self._draw_rects(ax, rect_data)
                
                # Draw lines
                line_data = {obj: val4diag[obj] for obj in objs.get('line', [])}
                if line_data : self._draw_lines(ax, line_data)
            
            plt.pause(self.display_time)
            plt.close()
        else:
            print("No solution found")
        
    def _draw_circles(self, ax, circ_data):
        """Draw points and their labels on a subplot."""
        for obj in circ_data:
            x, y, r = circ_data[obj]['x'], circ_data[obj]['y'], circ_data[obj]['r']
            point_circle = Circle((x, y), r, fill=False, color='black')
            ax.add_patch(point_circle)
            ax.annotate(obj, (x, y), xytext=(x, y + r + 0.1), annotation_clip=False)

    def _draw_points(self, ax, point_data):
        """Draw points and their labels on a subplot.
        
        Labels are rotated to avoid overlapping when points are close together.
        """
        for obj in point_data:
            x, y = point_data[obj]['x'], point_data[obj]['y']
            point_circle = Circle((x, y), 0.1, color='black')
            ax.add_patch(point_circle)
            
            # Option 1: 90° rotation
            # offset_x, offset_y = 0, 0.3  # Adjust vertical offset to place text above point
            # ax.annotate(obj, (x, y), xytext=(x + offset_x, y + offset_y), 
            #         annotation_clip=False, rotation=90, 
            #         ha='center', va='bottom')  # Horizontal align center, vertical align bottom
            
            # Option 2: 45° rotation (comment out Option 1 if using this)
            offset_x, offset_y = 0.1, 0.2  # Adjust offsets for 45° angle
            ax.annotate(obj, (x, y), xytext=(x + offset_x, y + offset_y), 
                       annotation_clip=False, rotation=45,
                       ha='left', va='bottom')  # Horizontal align left, vertical align bottom
    
    def _draw_lines(self, ax, line_data):
        for obj in line_data:
            x_start, y_start = line_data[obj]['x_start'], line_data[obj]['y_start']
            x_end, y_end = line_data[obj]['x_end'], line_data[obj]['y_end']
            
            # Draw the line
            ax.plot([x_start, x_end], [y_start, y_end], 'k-')
            
            # Place label at midpoint with small offset
            mid_x, mid_y = (x_start + x_end) / 2, (y_start + y_end) / 2
            ax.annotate(obj, (mid_x, mid_y), xytext=(mid_x + 0.1, mid_y - 0.4), annotation_clip=False)
    
    def _draw_rects(self, ax, rect_data):
        """Draw rectangles and their labels on a subplot."""
        # Calculate area for each rectangle for sorting
        rect_items = []
        for obj, data in rect_data.items():
            left = data['left_side']
            right = data['right_side']
            bottom = data['bottom']
            top = data['top']
            width = right - left
            height = top - bottom
            area = width * height
            rect_items.append((obj, data, area))
        
        # Sort rectangles by area in descending order (largest first)
        sorted_rects = sorted(rect_items, key=lambda x: x[2], reverse=True)
        
        # Define a color sequence
        color_sequence = [
            '#ADD8E6',  # Light blue
            '#F0E68C',  # Khaki
            '#98FB98',  # Pale green
            '#FFB6C1',  # Light pink
            '#DDA0DD',  # Plum
            '#E6E6FA',  # Lavender
            '#FFA07A',  # Light salmon
            '#B0E0E6',  # Powder blue
            '#D8BFD8',  # Thistle
            '#FAFAD2',  # Light goldenrod
        ]
        
        # Draw rectangles in sorted order
        for i, (obj, data, _) in enumerate(sorted_rects):
            left = data['left_side']
            right = data['right_side']
            bottom = data['bottom']
            top = data['top']
            
            # Calculate width and height
            width = right - left
            height = top - bottom
            
            # Get color from sequence
            color_idx = i % len(color_sequence)
            color = color_sequence[color_idx]
            
            # Create and add the rectangle
            rectangle = plt.Rectangle((left, bottom), width, height,
                                    fill=True,
                                    edgecolor='black',
                                    facecolor=color,
                                    alpha=0.5,
                                    linewidth=1)
            ax.add_patch(rectangle)
            
            # Place label at the center of the rectangle
            ax.annotate(obj, (left, top), 
            xytext=(left + width/2, top + 0.1),
            ha='center', va='bottom',
            annotation_clip=False)
        
        
    
    
        
        







