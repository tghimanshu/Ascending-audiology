# make case no custom - create exe and install by tomm 4pm
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import *
from tkcalendar import Calendar, DateEntry
from PIL import Image, ImageTk, ImageGrab
# import pyscreenshot as ImageGrab
# import tkinter.tix as tix
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from subprocess import CREATE_NO_WINDOW
import sqlite3
import json
import time
import pandas as pd
import chromedriver_autoinstaller
import os
import tkcap


try:
    chromedriver_autoinstaller.install()
except:
    pass
service = Service()
service.creationflags = CREATE_NO_WINDOW

# conn = sqlite3.connect(host='localhost', user='root', password='', database='ascending_audiology')
conn = sqlite3.connect('ascending_audiology.db')
cursor = conn.cursor()
# cursor = conn.cursor(buffered=True)
cursor.execute('''CREATE TABLE IF NOT EXISTS cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    number TEXT,
    age TEXT,
    gender TEXT,
    case_id INTEGER,
    date TEXT,
    complaints TEXT,
    graphs TEXT,
    comments TEXT,
    'r-oto' TEXT,
    'l-oto' TEXT,
    'r-rennie' TEXT,
    'l-rennie' TEXT,
    'weber' TEXT,
    'r-sat' TEXT,
    'l-sat' TEXT,
    'r-srt' TEXT,
    'l-srt' TEXT,
    'r-wrs' TEXT,
    'l-wrs' TEXT,
    'r-ulc' TEXT,
    'l-ulc' TEXT,
    'right-ear' TEXT,
    'left-ear' TEXT,
    'recommendation' TEXT

	table_constraints
);''')



def MainWindow(opened=False, openedData={}):
    """
    Main application window initialization and logic.

    This function sets up the Tkinter GUI, handles user interactions, manages the database,
    and controls the flow of the application. It supports creating new cases, opening existing
    cases, editing data, drawing audiograms, and generating reports.

    Args:
        opened (bool, optional): Flag indicating if the window is opening an existing case. Defaults to False.
        openedData (dict, optional): Dictionary containing data for the opened case if `opened` is True. Defaults to {}.

    Returns:
        None
    """
    # global Y
    
    # Function for Open Dialog
    def newCase():
        """
        Resets the application to start a new case.

        Destroys the current root window and re-initializes `MainWindow` to clear all fields and state.

        Args:
            None

        Returns:
            None
        """
        root.destroy()
        MainWindow()

    def openACase():
        """
        Opens a dialog to select and load an existing case from the database.

        Displays a list of cases in a Treeview. Users can sort, select, open, or delete cases.

        Args:
            None

        Returns:
            None
        """
        new_win = Toplevel()
        cursor.execute('SELECT * FROM cases')
        res = cursor.fetchall()
        tv = ttk.Treeview(new_win, show="headings")
        tv.pack()
        # sort
        def treeview_sort_column(tv, col, reverse):
            """
            Sorts the Treeview column.

            Args:
                tv (ttk.Treeview): The Treeview widget.
                col (str): The column identifier to sort by.
                reverse (bool): Whether to sort in descending order.

            Returns:
                None
            """
            l = [(tv.set(k, col), k) for k in tv.get_children('')]
            l.sort(reverse=reverse)

            # rearrange items in sorted positions
            for index, (val, k) in enumerate(l):
                tv.move(k, '', index)

            # reverse sort next time
            tv.heading(col, command=lambda: \
                    treeview_sort_column(tv, col, not reverse))
        #sort end
        tv['columns'] = ("Sr No.", "Name", "Date", "Case No.")
        tv.heading(0, text="Sr No.", command=lambda: treeview_sort_column(tv, "Sr No.", False))
        tv.heading(1, text="Name", command=lambda: treeview_sort_column(tv, "Name", False))
        tv.heading(2, text="Date", command=lambda: treeview_sort_column(tv, "Date", False))
        tv.heading(3, text="Case No.", command=lambda: treeview_sort_column(tv, "Case No.", False))
        tv.column(0, anchor=tk.N)
        tv.column(1, anchor=tk.N)
        tv.column(2, anchor=tk.N)
        tv.column(3, anchor=tk.N)
        for r in res:
            tv.insert('', 'end', values=(r[0], r[1], r[2], r[5]))
        def delete_the_data():
            """
            Deletes the selected case from the database.

            Args:
                None

            Returns:
                None
            """
            itemIndex = tv.focus()
            openedData = tv.item(itemIndex)
            cursor.execute('DELETE FROM cases WHERE id = ?', [openedData['values'][0]])
            conn.commit()
            new_win.destroy()
            openACase()
            pass

        def open_the_data():
            """
            Loads the selected case data and restarts MainWindow with the data.

            Args:
                None

            Returns:
                None
            """
            itemIndex = tv.focus()
            if itemIndex == '':
                messagebox.showerror(title="Open Error", message="No Case Seelected!")
                new_win.focus()
                return
            openedData = tv.item(itemIndex)
            opened = True
            new_win.destroy()
            root.destroy()
            MainWindow(opened, openedData)
            pass
        tv.bind('<Double-1>', lambda e: open_the_data())
        Button(new_win, text="Open", command=open_the_data).pack()
        Button(new_win, text="Delete", command=delete_the_data).pack()
        new_win.mainloop()
    if opened:
        cursor.execute("SELECT * FROM cases WHERE id = " + str(openedData['values'][0]))
        the_case = cursor.fetchone()
        # print(the_case)
    # Main Window Start
    root = tk.Tk()
    root.geometry("1920x1080")
    # print("The width of Tkinter window:", root.winfo_width())
    # print("The height of Tkinter window:", root.winfo_height())
    # root.set_theme("radiance")

    # root.state('zoomed')
    root.title("Ascending Audiology")
    
    def export():
        """
        Exports the entire database of cases to a CSV file.

        The 'graphs' column is excluded from the export.

        Args:
            None

        Returns:
            None
        """
        db_df = pd.read_sql_query("SELECT * FROM cases", conn)
        db_df = db_df.drop('graphs', axis=1)
        db_df.to_csv('database.csv', index=False)
        messagebox.showinfo(title='Success', message='Data Exported Successfully!')



    menubar = Menu(root)
    filemenu = Menu(menubar, tearoff=0)
    filemenu.add_command(label="New", command=newCase)
    filemenu.add_command(label="Open", command=openACase)
    filemenu.add_command(label="Export", command=export)


    menubar.add_cascade(menu = filemenu, label = "File")

    root.config(menu=menubar)
    
    # scrollbar

    main_frame = Frame(root)
    main_frame.pack(fill=BOTH, expand=1)

    my_canvas = Canvas(main_frame)
    my_canvas.pack(side=LEFT, fill=BOTH, expand=1)

    my_scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=my_canvas.yview)
    my_scrollbar.pack(side=RIGHT, fill=tk.Y)

    my_canvas.configure(yscrollcommand=my_scrollbar)
    my_canvas.bind('<Configure>', lambda e: my_canvas.configure(scrollregion=my_canvas.bbox('all')))
    def on_mousewheel(event):
        """
        Handles mouse wheel scrolling for the main canvas.

        Args:
            event (tk.Event): The mouse wheel event.

        Returns:
            None
        """
        my_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    my_canvas.bind_all("<MouseWheel>", on_mousewheel)


    window = Frame(my_canvas)

    my_canvas.create_window((0,0), window=window, anchor="nw")

    '''
        PERSONAL DETAILS
    '''
    personal_details = ttk.Frame(window)
    personal_details.pack(padx=20)

    # style = ttk.Style() 
    # style.configure('Pd.Entry', foreground ='green')

    # Entry
    name = ttk.Entry(personal_details, width=25)
    name.grid(row=0, column=1)
    age = ttk.Entry(personal_details, width=25)
    age.grid(row=0, column=3)
    gender = ttk.Frame(personal_details)
    gender.grid(row=0, column=5)
    myGender = StringVar()
    g_male = ttk.Radiobutton(gender, variable=myGender, text="Male", value="M")
    g_male.grid(row=0, column=0)
    g_female = ttk.Radiobutton(gender, variable=myGender, text="Female", value="F")
    g_female.grid(row=0, column=1)
    complaints = ttk.Entry(personal_details, width=100)
    complaints.grid(row=1, column=1, columnspan=5, sticky="we")
    case_id = ttk.Entry(personal_details, width=25)
    case_id.grid(row=1, column=7)
    number = ttk.Entry(personal_details, width=100)
    number.grid(row=2, column=1, columnspan=7, sticky="we")

    # Label
    name_label = ttk.Label(personal_details, text="Name: ")
    name_label.grid(row=0, column=0, padx=10, pady=10)
    age_label = ttk.Label(personal_details, text="Age: ")
    age_label.grid(row=0, column=2, padx=10, pady=10)
    gender_label = ttk.Label(personal_details, text="Gender: ")
    gender_label.grid(row=0, column=4, padx=10, pady=10)
    complaints_label = ttk.Label(personal_details, text="Consumer Complaints")
    complaints_label.grid(row=1, column=0, padx=10, pady=10)
    case_id_label = ttk.Label(personal_details, text="Case Id")
    case_id_label.grid(row=1, column=6, padx=10, pady=10)
    number_label = ttk.Label(personal_details, text="Phone Number: ")
    number_label.grid(row=2, column=0, padx=10, pady=10)

    '''
    GRAPHS
    '''
    if opened:
        points = json.loads(the_case[8])
        
    else:
        points = {
            'red_circle':[],
            'blue_X':[],
            'red_triangle':[],
            'blue_square':[],
            'red_open_bracket':[],
            'blue_close_bracket':[],
            'red_sq_bkt':[],
            'blue_sq_bkt': [],   
            'red_circle_nr':[],
            'blue_X_nr':[],
            'red_triangle_nr':[],
            'blue_square_nr':[],
            'red_open_bracket_nr':[],
            'blue_close_bracket_nr':[],
            'red_sq_bkt_nr':[],
            'blue_sq_bkt_nr': [],
            'red_unmasked_sf': [],
            'red_aided_sf':[],
            'blue_unmasked_sf': [],
            'blue_aided_sf':[]
        }

    points_count = {
        'red_circle': 0,
        'blue_X': 0,
        'red_triangle': 0,
        'blue_square': 0,
        'red_open_bracket': 0,
        'blue_close_bracket': 0,
        'red_sq_bkt': 0,
        'blue_sq_bkt': 0,
        'red_circle_nr': 0,
        'blue_X_nr': 0,
        'red_triangle_nr': 0,
        'blue_square_nr': 0,
        'red_open_bracket_nr': 0,
        'blue_close_bracket_nr': 0,
        'red_sq_bkt_nr': 0,
        'blue_sq_bkt_nr': 0,
            'red_unmasked_sf': 0,
            'red_aided_sf': 0,
            'blue_unmasked_sf': 0,
            'blue_aided_sf':0
    }

    X = 378
    Y = 378
    GRID = 27
    YGRID = 13.5

    graph_axis = PhotoImage(file='graph_axis.png')
    my_graph = Frame(window)
    my_graph.pack()
    le_graph_frame = Frame(my_graph, width=436, height=436, background="red")
    re_graph_frame = Frame(my_graph, width=436, height=436, background="bisque")

    le_graph_frame.grid(row=0, column=0)
    re_graph_frame.grid(row=0, column=2)

    le_graph_label = Label(le_graph_frame, image=graph_axis)
    re_graph_label = Label(re_graph_frame, image=graph_axis)

    le_graph_label.place(x=0, y=0, relwidth=1, relheight=1)
    re_graph_label.place(x=0, y=0, relwidth=1, relheight=1)

    c = tk.Canvas(le_graph_frame, width=X+1, height=Y+1,
                highlightthickness=0, bg='white')
    c.place(x=51, y=10)

    c2 = tk.Canvas(re_graph_frame, width=X+1, height=Y+1,
                highlightthickness=0, bg='white')
    c2.place(x=51, y=10)


    ov_size = (6, 6)


    for i in range(0, Y+GRID, GRID):
        c.create_line(0, i, X, i, fill='#999')
    for i in range(0, X+GRID, GRID):
        if (i % 2 == 0 and i != 0):
            if i < 150:
                continue
            if i > 350:
                c.create_line(i, 0, i, Y, fill="#999")
                continue
            c.create_line(i, 0, i, Y, dash=(1,1), fill='#999')
        else:
            c.create_line(i, 0, i, Y, fill='#999')

    for i in range(0, Y + GRID, GRID):
        c2.create_line(0, i, X, i, fill='#999')
    for i in range(0, X+GRID, GRID):
        if (i%2==0 and i != 0):
            if i < 150:
                continue
            if i > 350:
                c2.create_line(i, 0, i, Y, fill="#999")
                continue
            c2.create_line(i, 0, i, Y, dash=(1,1), fill='#999')
        else:
            c2.create_line(i, 0, i, Y, fill='#999')

    ov = c.create_oval(-3, -3, 3, 3, tags='le_point', fill='red')
    ov = c2.create_oval(-3, -3, 3, 3, tags='re_point', fill='red')


    def le_get_oval_centre(coords):
        """
        Calculates the center coordinates of an oval.

        Args:
            coords (list): A list of coordinates [x1, y1, x2, y2].

        Returns:
            list: A list [center_x, center_y].
        """
        x = (coords[0] + coords[2])//2
        y = (coords[1] + coords[3])//2
        return [x, y]

    def re_get_oval_centre(coords):
        """
        Calculates the center coordinates of an oval for the right ear graph.

        Args:
            coords (list): A list of coordinates [x1, y1, x2, y2].

        Returns:
            list: A list [center_x, center_y].
        """
        x = (coords[0] + coords[2])//2
        y = (coords[1] + coords[3])//2
        return [x, y]


    def le_set_oval_coords(t, xy):
        """
        Sets the coordinates of the specified oval on the left ear graph.

        Args:
            t (int): The canvas item ID of the oval.
            xy (tuple): A tuple (x, y) representing the new center coordinates.

        Returns:
            None
        """
        x, y = xy
        c.coords(t, (x - 5, y - 5, x + 5, y + 5))

    def re_set_oval_coords(t, xy):
        """
        Sets the coordinates of the specified oval on the right ear graph.

        Args:
            t (int): The canvas item ID of the oval.
            xy (tuple): A tuple (x, y) representing the new center coordinates.

        Returns:
            None
        """
        x, y = xy
        c2.coords(t, (x - 5, y - 5, x + 5, y + 5))

    def le_check_y_for_same(arg, x_chord, y_chord):
        """
        Checks if a point already exists at the given X coordinate on the left ear graph for a specific symbol type.
        If it exists, the old point is removed.

        Args:
            arg (str): The symbol type/key in the `points` dictionary.
            x_chord (int): The X coordinate.
            y_chord (int): The Y coordinate (not used for matching, but for logging if needed).

        Returns:
            bool: True if a point was found and removed, False otherwise.
        """
        exists_any = False
        temp_items = []
        for item in points[arg]:
            if item[0] == x_chord:
                t = c.find_withtag(item[2])
                c.delete(t)
                # temp_items.append([x_chord, y_chord, item[2]])
                # print('exists')
                exists_any = True
            else:
                temp_items.append(item)
            pass
        points[arg] = temp_items
        return exists_any

    def re_check_y_for_same(arg, x_chord, y_chord):
        """
        Checks if a point already exists at the given X coordinate on the right ear graph for a specific symbol type.
        If it exists, the old point is removed.

        Args:
            arg (str): The symbol type/key in the `points` dictionary.
            x_chord (int): The X coordinate.
            y_chord (int): The Y coordinate.

        Returns:
            bool: True if a point was found and removed, False otherwise.
        """
        exists_any = False
        temp_items = []
        for item in points[arg]:
            if item[0] == x_chord:
                t = c2.find_withtag(item[2])
                c2.delete(t)
                # temp_items.append([x_chord, y_chord, item[2]])
                # print('exists')
                exists_any = True
            else:
                temp_items.append(item)
            pass
        points[arg] = temp_items
        return exists_any

    def le_remove_points(e):
        """
        Removes points from the left ear graph based on the current cursor position.
        Triggered by a mouse click when in 'remove points' mode.

        Args:
            e (tk.Event): The mouse event.

        Returns:
            None
        """
        # ex = e.x
        # ey = e.y
        t = c.find_withtag('le_point')
        ex,ey = le_get_oval_centre(c.bbox(t))
        for arg in points.keys():
            temp = []
            for i in points[arg]:
                # print(ex, ey, i[0], i[1])
                if (i[0] == ex and i[1] == ey):
                    c.delete(i[2])
                    continue
                temp.append(i)
            points[arg] = temp
        le_create_graph_lines()

    def re_remove_points(e):
        """
        Removes points from the right ear graph based on the current cursor position.
        Triggered by a mouse click when in 'remove points' mode.

        Args:
            e (tk.Event): The mouse event.

        Returns:
            None
        """
        # ex = e.x
        # ey = e.y
        t = c2.find_withtag('re_point')
        ex,ey = re_get_oval_centre(c2.bbox(t))
        for arg in points.keys():
            temp = []
            for i in points[arg]:
                # print(ex, ey, i[0], i[1])
                if (i[0] == ex and i[1] == ey):
                    c2.delete(i[2])
                    continue
                temp.append(i)
            points[arg] = temp
        re_create_graph_lines()

    def le_filter_points():
        """
        Filters and sorts points for the left ear graph to prepare for line drawing.
        Separates points into categories (AC/BC, Masked/Unmasked) and handles overlaps.

        Args:
            None

        Returns:
            dict: A dictionary of filtered and sorted points keyed by category.
        """
        temp_points = {
            'red_circle': points['red_circle']+points['red_circle_nr']+points['red_triangle']+points['red_triangle_nr'],
            'blue_X': points['blue_X']+points['blue_X_nr']+points['blue_square']+points['blue_square_nr'],
            'red_open_bracket':points['red_open_bracket']+points['red_open_bracket_nr']+points['red_sq_bkt']+points['red_sq_bkt_nr'],
            'blue_close_bracket': points['blue_close_bracket'] + points['blue_close_bracket_nr'] + points['blue_sq_bkt'] + points['blue_sq_bkt_nr']
        }
        new_temp_points = {}
        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            temp_points[arg] = lines
        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            new_temp_points[arg] = []
            for i, a in enumerate(temp_points[arg]):
                try:
                    if a[0] == temp_points[arg][i + 1][0]:
                        if 'unmasked' in a[2]:
                            # new_temp_points[arg].append(a)
                            continue
                        if 'masked' in a[2]:
                            new_temp_points[arg].append(a)
                        pass
                    else:
                        new_temp_points[arg].append(a)
                except IndexError:
                    new_temp_points[arg].append(a)
        return new_temp_points
    def re_filter_points():
        """
        Filters and sorts points for the right ear graph to prepare for line drawing.
        Separates points into categories and handles overlaps.

        Args:
            None

        Returns:
            dict: A dictionary of filtered and sorted points keyed by category.
        """
        temp_points = {
            'red_circle': points['red_circle']+points['red_circle_nr']+points['red_triangle']+points['red_triangle_nr'],
            'blue_X': points['blue_X']+points['blue_X_nr']+points['blue_square']+points['blue_square_nr'],
            'red_open_bracket':points['red_open_bracket']+points['red_open_bracket_nr']+points['red_sq_bkt']+points['red_sq_bkt_nr'],
            'blue_close_bracket': points['blue_close_bracket'] + points['blue_close_bracket_nr'] + points['blue_sq_bkt'] + points['blue_sq_bkt_nr']
        }
        new_temp_points = {}
        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            temp_points[arg] = lines
        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            new_temp_points[arg] = []
            for i, a in enumerate(temp_points[arg]):
                try:
                    if a[0] == temp_points[arg][i + 1][0]:
                        if 'unmasked' in a[2]:
                            # new_temp_points[arg].append(a)
                            continue
                        if 'masked' in a[2]:
                            new_temp_points[arg].append(a)
                        pass
                    else:
                        new_temp_points[arg].append(a)
                except IndexError:
                    new_temp_points[arg].append(a)
        return new_temp_points

    def le_create_graph_lines():
        """
        Draws connecting lines between points on the left ear graph.
        Redraws all lines based on the current set of points.

        Args:
            None

        Returns:
            None
        """
        # t = c.find()
        c.delete('lines')

        temp_points = {
            'red_circle': points['red_circle']+points['red_circle_nr']+points['red_triangle']+points['red_triangle_nr'],
            'blue_X': points['blue_X']+points['blue_X_nr']+points['blue_square']+points['blue_square_nr'],
            'red_open_bracket':points['red_open_bracket']+points['red_open_bracket_nr']+points['red_sq_bkt']+points['red_sq_bkt_nr'],
            'blue_close_bracket': points['blue_close_bracket']+points['blue_close_bracket_nr']+points['blue_sq_bkt']+points['blue_sq_bkt_nr']
            }

        temp_points = le_filter_points()
        
        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            for i, p in enumerate(lines):
                try:
                    if ('_nr' not in lines[i][2] and '_nr' not in lines[i + 1][2] and 'blue' not in lines[i][2] and 'blue' not in lines[i + 1][2]):
                        if 'circle' in lines[i][2] or 'triangle' in lines[i][2]:
                            c.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, fill='red', tags='lines')
                            try:
                                c.tag_lower('lines', lines[i][2])
                            except:
                                pass
                        elif 'open' in lines[i][2] or 'sq' in lines[i][2]:
                            c.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, dash=(4, 1), fill='red', tags='lines')
                            try:
                                c.tag_lower('lines', lines[i][2])
                            except:
                                pass
                        else:
                            c.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, fill='red', tags='lines')
                            try:
                                c.tag_lower('lines', lines[i][2])
                            except:
                                pass
                        # c.find_withtag('lines')
                except IndexError:
                    pass

    def re_create_graph_lines():
        """
        Draws connecting lines between points on the right ear graph.
        Redraws all lines based on the current set of points.

        Args:
            None

        Returns:
            None
        """
        # t = c.find()
        c2.delete('lines')

        temp_points = {
            'red_circle': points['red_circle']+points['red_circle_nr']+points['red_triangle']+points['red_triangle_nr'],
            'blue_X': points['blue_X']+points['blue_X_nr']+points['blue_square']+points['blue_square_nr'],
            'red_open_bracket':points['red_open_bracket']+points['red_open_bracket_nr']+points['red_sq_bkt']+points['red_sq_bkt_nr'],
            'blue_close_bracket': points['blue_close_bracket']+points['blue_close_bracket_nr']+points['blue_sq_bkt']+points['blue_sq_bkt_nr']
            }
            
        temp_points = le_filter_points()

        for arg in temp_points.keys():
            lines = sorted(temp_points[arg], key=lambda item: item[0])
            for i, p in enumerate(lines):
                try:
                    if ('_nr' not in lines[i][2] and '_nr' not in lines[i + 1][2] and 'red' not in lines[i][2] and 'red' not in lines[i + 1][2]):
                        if 'X' in lines[i][2] or 'square' in lines[i][2]:
                            c2.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, fill='blue', tags='lines')
                            c2.tag_lower('lines', lines[i][2])
                        elif 'close' in lines[i][2] or 'sq' in lines[i][2]:
                            c2.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, dash=(4, 1), fill='blue', tags='lines')
                            c2.tag_lower('lines', lines[i][2])
                        else:
                            c2.create_line(p[0], p[1], lines[i + 1][0], lines[i + 1][1], width=2, fill='blue', tags='lines')
                            c2.tag_lower('lines', lines[i][2])

                except IndexError:
                    pass

    def le_evn(e, arg):
        """
        Handles mouse click events on the left ear canvas to place symbols.
        Adds a new point/symbol at the cursor location and updates the graph lines.

        Args:
            e (tk.Event): The mouse event.
            arg (str): The type of symbol to place (e.g., 'red_circle', 'red_triangle').

        Returns:
            None
        """
        xx = c.canvasx(e.x)
        yy = c.canvasy(e.y)
        t = c.find_withtag('le_point')
        oc = le_get_oval_centre(c.bbox(t))
        if (arg == 'red_unmasked_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_text(oc[0], oc[1], text='S',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if (arg == 'red_aided_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_text(oc[0], oc[1], text='A',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if (arg == 'red_circle'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_circle, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if (arg == 'red_triangle'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_triangle, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if(arg == 'red_open_bracket'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0]-7.5, oc[1], image=red_open_bracket, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if(arg == 'red_sq_bkt'):    
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0]-7.5, oc[1], image=red_sq_bkt, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        # No Response
        if (arg == 'red_circle_nr'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_circle_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if (arg == 'red_triangle_nr'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_triangle_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if(arg == 'red_open_bracket_nr'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0]-15, oc[1], image=red_open_bracket_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()
        if(arg == 'red_sq_bkt_nr'):    
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0]-20, oc[1], image=red_sq_bkt_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            le_create_graph_lines()


    def re_evn(e, arg):
        """
        Handles mouse click events on the right ear canvas to place symbols.
        Adds a new point/symbol at the cursor location and updates the graph lines.

        Args:
            e (tk.Event): The mouse event.
            arg (str): The type of symbol to place (e.g., 'blue_X', 'blue_square').

        Returns:
            None
        """
        xx = c2.canvasx(e.x)
        yy = c2.canvasy(e.y)
        t = c2.find_withtag('re_point')
        oc = re_get_oval_centre(c2.bbox(t))
        if (arg == 'blue_unmasked_sf'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_text(oc[0], oc[1], text='S',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            print(points)
        if (arg == 'blue_aided_sf'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_text(oc[0], oc[1], text='A',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            print(points)
        if(arg == 'blue_X'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_X, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_square'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_square, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_close_bracket'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0]+7.5, oc[1], image=blue_close_bracket, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_sq_bkt'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0]+7.5, oc[1], image=blue_sq_bkt, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        # No Response
        if(arg == 'blue_X_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_X_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_square_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_square_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_close_bracket_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0]+15, oc[1], image=blue_close_bracket_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()
        if(arg == 'blue_sq_bkt_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0]+21, oc[1], image=blue_sq_bkt_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            re_create_graph_lines()


    red_circle = Image.open("images/red_circle.png")
    red_circle = red_circle.resize((15, 15), Image.ANTIALIAS)
    red_circle = ImageTk.PhotoImage(red_circle)

    blue_X = Image.open("images/blue_X.png")
    blue_X = blue_X.resize((15, 15), Image.ANTIALIAS)
    blue_X = ImageTk.PhotoImage(blue_X)

    red_triangle = Image.open("images/red_triangle.png")
    red_triangle = red_triangle.resize((15, 15), Image.ANTIALIAS)
    red_triangle = ImageTk.PhotoImage(red_triangle)

    blue_square = Image.open("images/blue_square.png")
    blue_square = blue_square.resize((15, 15), Image.ANTIALIAS)
    blue_square = ImageTk.PhotoImage(blue_square)

    red_open_bracket = Image.open("images/red_open_bracket.png")
    red_open_bracket = red_open_bracket.resize((15, 15), Image.ANTIALIAS)
    red_open_bracket = ImageTk.PhotoImage(red_open_bracket)

    blue_close_bracket = Image.open("images/blue_close_bracket.png")
    blue_close_bracket = blue_close_bracket.resize((15, 15), Image.ANTIALIAS)
    blue_close_bracket = ImageTk.PhotoImage(blue_close_bracket)

    red_sq_bkt = Image.open("images/red_sq_bkt.png")
    red_sq_bkt = red_sq_bkt.resize((15, 15), Image.ANTIALIAS)
    red_sq_bkt = ImageTk.PhotoImage(red_sq_bkt)

    blue_sq_bkt = Image.open("images/blue_sq_bkt.png")
    blue_sq_bkt = blue_sq_bkt.resize((15, 15), Image.ANTIALIAS)
    blue_sq_bkt = ImageTk.PhotoImage(blue_sq_bkt)

    # No Response


    red_circle_nr = Image.open("images/red_circle_nr.png")
    red_circle_nr = red_circle_nr.resize((30, 30), Image.ANTIALIAS)
    red_circle_nr = ImageTk.PhotoImage(red_circle_nr)

    blue_X_nr = Image.open("images/blue_X_nr.png")
    blue_X_nr = blue_X_nr.resize((30, 30), Image.ANTIALIAS)
    blue_X_nr = ImageTk.PhotoImage(blue_X_nr)

    red_triangle_nr = Image.open("images/red_triangle_nr.png")
    red_triangle_nr = red_triangle_nr.resize((30, 30), Image.ANTIALIAS)
    red_triangle_nr = ImageTk.PhotoImage(red_triangle_nr)

    blue_square_nr = Image.open("images/blue_square_nr.png")
    blue_square_nr = blue_square_nr.resize((30, 30), Image.ANTIALIAS)
    blue_square_nr = ImageTk.PhotoImage(blue_square_nr)

    red_open_bracket_nr = Image.open("images/red_open_bracket_nr.png")
    red_open_bracket_nr = red_open_bracket_nr.resize((30, 30), Image.ANTIALIAS)
    red_open_bracket_nr = ImageTk.PhotoImage(red_open_bracket_nr)

    blue_close_bracket_nr = Image.open("images/blue_close_bracket_nr.png")
    blue_close_bracket_nr = blue_close_bracket_nr.resize((30, 30), Image.ANTIALIAS)
    blue_close_bracket_nr = ImageTk.PhotoImage(blue_close_bracket_nr)

    red_sq_bkt_nr = Image.open("images/red_sq_bkt_nr.png")
    red_sq_bkt_nr = red_sq_bkt_nr.resize((40, 40), Image.ANTIALIAS)
    red_sq_bkt_nr = ImageTk.PhotoImage(red_sq_bkt_nr)

    blue_sq_bkt_nr = Image.open("images/blue_sq_bkt_nr.png")
    blue_sq_bkt_nr = blue_sq_bkt_nr.resize((40, 40), Image.ANTIALIAS)
    blue_sq_bkt_nr = ImageTk.PhotoImage(blue_sq_bkt_nr)


    active_btn = ""
    def insert_image(arg1, arg2, text):
        """
        Activates the drawing mode for a specific symbol pair (Left/Right).
        Binds the click events to the respective canvas functions.

        Args:
            arg1 (str): The left ear symbol type.
            arg2 (str): The right ear symbol type.
            text (str): The text identifier of the active button.

        Returns:
            None
        """
        c.bind('<Button-1>', lambda event, arg=arg1: le_evn(event, arg))
        c2.bind('<Button-1>', lambda event, arg=arg2: re_evn(event, arg2))
        nonlocal active_btn
        active_btn = text
        for w in graph_button_frame.winfo_children():
            # print(w.cget('command'))
            # if not 'Cancel' in w.cget('text'):
            #     w.config(state="disable")
            if text == w.cget('text'):
                w.config(state="disable")
            else:
                w.config(state="normal")
        # graph_button_frame.find
            
        
    def cancel_all():
        """
        Cancels the current drawing action and unbinds mouse events from the canvas.

        Args:
            None

        Returns:
            None
        """
        c.unbind('<Button-1>')
        c2.unbind('<Button-1>')
        for w in graph_button_frame.winfo_children():
            w.config(state='normal')
        pass

    def le_mot(e):
        """
        Handles mouse motion on the left ear canvas to show a cursor guide.
        Snaps the guide to the nearest grid point.

        Args:
            e (tk.Event): The mouse motion event.

        Returns:
            None
        """
        xg = (e.x+GRID/2)//GRID
        yg = (e.y+YGRID/2)//YGRID
        t = c.find_withtag('le_point')
        if e.x <= 3 or e.y <= 3:
            le_set_oval_coords(t, (xg * GRID-10, yg * GRID-10))
        elif e.x >= 374 or e.y >= 365:
            le_set_oval_coords(t, (xg * GRID+10, yg * GRID+10))
        else:
            le_set_oval_coords(t, (xg * GRID, yg * YGRID))
        

    def re_mot(e):
        """
        Handles mouse motion on the right ear canvas to show a cursor guide.
        Snaps the guide to the nearest grid point.

        Args:
            e (tk.Event): The mouse motion event.

        Returns:
            None
        """
        xg = (e.x+GRID/2)//GRID
        yg = (e.y+YGRID/2)//YGRID
        t = c2.find_withtag('re_point')
        if e.x <= 3 or e.y <= 3:
            re_set_oval_coords(t, (xg * GRID - 10, yg * GRID - 10))
        elif e.x >= 374 or e.y >= 365:
            re_set_oval_coords(t, (xg * GRID + 10, yg * GRID + 10))
        else:
            re_set_oval_coords(t, (xg*GRID, yg*YGRID))

        
    c.bind('<Motion>', le_mot)
    c2.bind('<Motion>', re_mot)


    def le_evn_opened(arg, p):
        """
        Re-draws points on the left ear graph when opening an existing case.

        Args:
            arg (str): The symbol type.
            p (list): The point data [x, y, tag].

        Returns:
            None
        """
        oc = (p[0], p[1])
        if (arg == 'red_unmasked_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_text(oc[0], oc[1], text='S',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if (arg == 'red_aided_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_text(oc[0], oc[1], text='A',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if (arg == 'red_circle'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_circle, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if (arg == 'red_triangle'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_triangle, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if(arg == 'red_open_bracket'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_open_bracket, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if(arg == 'red_sq_bkt'):    
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_sq_bkt, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        # No Response
        if (arg == 'red_circle_nr'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_circle_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if (arg == 'red_triangle_nr'):   
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_triangle_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if(arg == 'red_open_bracket_nr'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0], oc[1], image=red_open_bracket_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            # try:
            #     le_create_graph_lines()
            # except:
            #     pass
        if(arg == 'red_sq_bkt_nr'):    
            le_check_y_for_same(arg, oc[0], oc[1])
            c.create_image(oc[0]-20, oc[1], image=red_sq_bkt_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0]-20, oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1

    def re_evn_opened(arg, p):
        """
        Re-draws points on the right ear graph when opening an existing case.

        Args:
            arg (str): The symbol type.
            p (list): The point data [x, y, tag].

        Returns:
            None
        """
        oc = (p[0], p[1])
        if (arg == 'blue_unmasked_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c2.create_text(oc[0], oc[1], text='S',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if (arg == 'blue_aided_sf'):
            le_check_y_for_same(arg, oc[0], oc[1])
            c2.create_text(oc[0], oc[1], text='A',font='calibri 20', tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
        if(arg == 'blue_X'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_X, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg] += 1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_square'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_square, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg] += 1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_close_bracket'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_close_bracket, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_sq_bkt'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_sq_bkt, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg] += 1
            try:
                re_create_graph_lines()
            except:
                pass
        # No Response
        if(arg == 'blue_X_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_X_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg] += 1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_square_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_square_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_close_bracket_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0], oc[1], image=blue_close_bracket_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0], oc[1], arg+str(points_count[arg])])
            points_count[arg] += 1
            try:
                re_create_graph_lines()
            except:
                pass
        if(arg == 'blue_sq_bkt_nr'):
            re_check_y_for_same(arg, oc[0], oc[1])
            c2.create_image(oc[0]+20, oc[1], image=blue_sq_bkt_nr, tags=arg+str(points_count[arg]))
            points[arg].append([oc[0]+20, oc[1], arg+str(points_count[arg])])
            points_count[arg]+=1
            try:
                re_create_graph_lines()
            except:
                pass
    


    def display_points():
        """
        Debug function to print points.

        Args:
            None

        Returns:
            None
        """
        # print(points)
        for a in points.values():
            # print(len(a))
            pass

    def bind_remove_points():
        """
        Activates the 'remove points' mode.
        Unbinds symbol placement events and binds removal events to the canvases.

        Args:
            None

        Returns:
            None
        """
        c.unbind('<Button-1>')
        c.bind('<Button-1>', le_remove_points)
        c2.unbind('<Button-1>')
        c2.bind('<Button-1>', re_remove_points)
        for w in graph_button_frame.winfo_children():
            if 'Remove' in w.cget('text'):
                w.config(state="disable")
            else:
                w.config(state="normal")

    def create_ss():
        """
        Captures screenshots of the left and right ear graphs.
        Saves the images to the template directory for reporting.

        Args:
            None

        Returns:
            None
        """
        box = (le_graph_frame.winfo_rootx(),le_graph_frame.winfo_rooty(),le_graph_frame.winfo_rootx()+le_graph_frame.winfo_width(),le_graph_frame.winfo_rooty() + le_graph_frame.winfo_height())
        # box = (le_graph_frame.winfo_rootx(),le_graph_frame.winfo_rooty(), 500 , 500)
        box2 = (re_graph_frame.winfo_rootx(), re_graph_frame.winfo_rooty(), re_graph_frame.winfo_rootx() + re_graph_frame.winfo_width(), re_graph_frame.winfo_rooty() + re_graph_frame.winfo_height())
        # time.sleep(2)
        # print(box)
        # print("above is the values")
        grab = ImageGrab.grab(bbox=box)
        grab2 = ImageGrab.grab(bbox=box2)
        # grab3 = ImageGrab.grab()
        # grab3.save("template/kachra.png")
        grab.save('template/left_ear.png')
        grab2.save('template/right_ear.png')

    
    def take_ss(repeat=True):
        """
        Prepares canvases and calls `create_ss` to take screenshots.
        Temporarily hides cursor points before capturing.

        Args:
            repeat (bool): A hack to ensure the screenshot captures correctly by repeating the process once.

        Returns:
            None
        """
        c.itemconfigure('le_point', state='hidden')
        c2.itemconfigure('re_point', state='hidden')
        # my_canvas.yview_moveto(float(0))
        create_ss()
        if repeat:
            take_ss(False)
            pass
    
    def copy_func(_from, _to):
        """
        Copies points from one symbol type to another.

        Args:
            _from (str): The source symbol type key.
            _to (str): The destination symbol type key.

        Returns:
            None
        """
        print(points[_from])
        print(points[_to])
        for a in points[_to]:
            c2.delete(a[2])
        points[_to] = points[_from]
        for a in points[_to]:
            a[2].replace(_from, _to)

    def copy_func_rev(_to, _from):
        """
        Copies points from one symbol type to another (reverse direction).

        Args:
            _to (str): The destination symbol type key.
            _from (str): The source symbol type key.

        Returns:
            None
        """
        print(points[_from])
        print(points[_to])
        for a in points[_to]:
            c.delete(a[2])
        points[_to] = points[_from]
        for a in points[_to]:
            a[2].replace(_from, _to)


    def copy_left_to_right():
        """
        Copies all points from the left ear graph to the right ear graph for the active symbol type.

        Args:
            None

        Returns:
            None
        """
        if (active_btn == "Unmasked AC"):
            copy_func("red_circle", "blue_X")
        if (active_btn == "Masked AC"):
            copy_func("red_triangle", "blue_square")
        if (active_btn == "Unmasked BC"):
            copy_func("red_open_braket", "blue_close_bracket")
        if (active_btn == "Masked AC"):
            copy_func("red_sq_bkt", "blue_sq_bkt")

        if (active_btn == "Unmasked AC NR"):
            copy_func("red_circle_nr", "blue_X_nr")
        if (active_btn == "Masked AC NR"):
            copy_func("red_traingle_nr", "blue_square_nr")
        if (active_btn == "Unmasked BC NR"):
            copy_func("red_open_braket_nr", "blue_close_bracket_nr")
        if (active_btn == "Masked AC NR"):
            copy_func("red_sq_bkt_nr", "blue_sq_bkt_nr")

        if (active_btn == "Unmasked SF"):
            copy_func("red_unmased_sf", "blue_unmasked_sf")
        if (active_btn == "Aided SF"):
            copy_func("red_aided_sf", "blue_aided_sf")

        for arg in points.keys():
            for p in points[arg]:
                if 'red' in arg:
                    le_evn_opened(arg, p)
                elif 'blue' in arg:
                    re_evn_opened(arg, p)
        le_create_graph_lines()
        re_create_graph_lines()
        pass

    def copy_right_to_left():
        """
        Copies all points from the right ear graph to the left ear graph for the active symbol type.

        Args:
            None

        Returns:
            None
        """
        if (active_btn == "Unmasked AC"):
            copy_func_rev("red_circle", "blue_X")
        if (active_btn == "Masked AC"):
            copy_func_rev("red_triangle", "blue_square")
        if (active_btn == "Unmasked BC"):
            copy_func_rev("red_open_braket", "blue_close_bracket")
        if (active_btn == "Masked AC"):
            copy_func_rev("red_sq_bkt", "blue_sq_bkt")

        if (active_btn == "Unmasked AC NR"):
            copy_func_rev("red_circle_nr", "blue_X_nr")
        if (active_btn == "Masked AC NR"):
            copy_func_rev("red_traingle_nr", "blue_square_nr")
        if (active_btn == "Unmasked BC NR"):
            copy_func_rev("red_open_braket_nr", "blue_close_bracket_nr")
        if (active_btn == "Masked AC NR"):
            copy_func_rev("red_sq_bkt_nr", "blue_sq_bkt_nr")

        if (active_btn == "Unmasked SF"):
            copy_func_rev("red_unmased_sf", "blue_unmasked_sf")
        if (active_btn == "Aided SF"):
            copy_func_rev("red_aided_sf", "blue_aided_sf")

        for arg in points.keys():
            for p in points[arg]:
                if 'red' in arg:
                    le_evn_opened(arg, p)
                elif 'blue' in arg:
                    re_evn_opened(arg, p)
        le_create_graph_lines()
        re_create_graph_lines()
        pass
        


    graph_button_frame = Frame(my_graph)
    graph_button_frame.grid(row=0, column=1, padx=10)

    um_ac = Button(graph_button_frame, text="Unmasked AC", command=lambda x='red_circle', y='blue_X', text="Unmasked AC": insert_image(x, y, text)).pack(fill="x", pady=2)
    m_ac = Button(graph_button_frame, text="Masked AC", command=lambda x='red_triangle', y='blue_square', text="Masked AC": insert_image(x, y, text)).pack(fill="x", pady=2)
    um_bc = Button(graph_button_frame, text="Unmasked BC", command=lambda x='red_open_bracket', y='blue_close_bracket', text="Unmasked BC": insert_image(x, y, text)).pack(fill="x", pady=2)
    m_bc = Button(graph_button_frame, text="Masked BC", command=lambda x='red_sq_bkt', y='blue_sq_bkt', text="Masked BC": insert_image(x, y, text)).pack(fill="x", pady=2)

    um_ac = Button(graph_button_frame, text="Unmasked AC NR", command=lambda x='red_circle_nr', y='blue_X_nr', text="Unmasked AC NR": insert_image(x, y, text)).pack(fill="x", pady=2)
    m_ac = Button(graph_button_frame, text="Masked AC NR", command=lambda x='red_triangle_nr', y='blue_square_nr', text="Masked AC NR": insert_image(x, y, text)).pack(fill="x", pady=2)
    um_bc = Button(graph_button_frame, text="Unmasked BC NR", command=lambda x='red_open_bracket_nr', y='blue_close_bracket_nr', text="Unmasked BC NR": insert_image(x, y, text)).pack(fill="x", pady=2)
    m_bc = Button(graph_button_frame, text="Masked BC NR", command=lambda x='red_sq_bkt_nr', y='blue_sq_bkt_nr', text="Masked BC NR": insert_image(x, y, text)).pack(fill="x", pady=2)
    u_sf = Button(graph_button_frame, text="Unmasked SF", command=lambda x='red_unmasked_sf', y='blue_unmasked_sf', text="Unmasked SF": insert_image(x, y, text)).pack(fill="x", pady=2)
    a_sf = Button(graph_button_frame, text="Aided SF", command=lambda x='red_aided_sf', y='blue_aided_sf', text="Aided SF": insert_image(x, y, text)).pack(fill="x", pady=2)

    rem_points = Button(graph_button_frame, bg='lightblue', text='Remove Points', command=bind_remove_points).pack(fill="x", pady=2)
    copy_last_left = Button(graph_button_frame, bg='lightblue', text='Copy LTR', command=copy_left_to_right).pack(fill="x", pady=2)
    copy_last_right = Button(graph_button_frame, bg='lightblue', text='Copy RTL', command=copy_right_to_left).pack(fill="x", pady=2)

    span_ss = Button(graph_button_frame, text='Get SS', bg='lightgreen', command=take_ss).pack(fill="x", pady=2)

    # span_ss = Button(graph_button_frame, text='Cancel', command=cancel_all).pack(fill="x", pady=10)

    '''
    COMMENTS
    '''

    comment = Frame(window)
    comment.pack(padx=20)

    comments = ttk.Entry(comment, width=100)
    comments.grid(row=0, column=1, columnspan=7, sticky="we")

    comments_label = ttk.Label(comment, text="Comments : ")
    comments_label.grid(row=0, column=0, padx=10, pady=10)



    '''
    TABLES
    '''
    tables = ttk.Frame(window)
    tables.pack(padx=20)

    '''
    OTOSCOPY TABLE
    '''

    oto_table = ttk.Frame(tables)
    oto_table.grid(row=0, column=0, padx=20)

    oto_title = ttk.Label(oto_table, text="OTOSCOPY")
    oto_title.grid(row=0, column=0, columnspan=2)

    oto_right = ttk.Entry(oto_table)
    oto_right.grid(row=2, column=0, padx=5)
    oto_left = ttk.Entry(oto_table)
    oto_left.grid(row=2, column=1, padx=5)

    oto_right_label = ttk.Label(oto_table, text="Right")
    oto_right_label.grid(row=1, column=0)
    oto_left_label = ttk.Label(oto_table, text="Left")
    oto_left_label.grid(row=1, column=1)

    '''
    TUNING FORK TABLE
    '''

    tf_table = ttk.Frame(tables)
    tf_table.grid(row=0, column=1, padx=20)

    tfr_right = ttk.Entry(tf_table)
    tfr_right.grid(row=2, column=1, padx=5)
    tfr_left = ttk.Entry(tf_table)
    tfr_left.grid(row=2, column=2, padx=5)

    # tfw_right = ttk.Entry(tf_table)
    # tfw_right.grid(row=3, column=1, padx=5)
    # tfw_left = ttk.Entry(tf_table)
    # tfw_left.grid(row=3, column=2, padx=5)

    tf_r = ttk.Label(tf_table, text="Rinne")
    tf_r.grid(row=2, column=0)
    tf_w = ttk.Label(tf_table, text="Weber")
    tf_w.grid(row=3, column=0)

    tf_right_label = ttk.Label(tf_table, text="Right")
    tf_right_label.grid(row=1, column=1)
    tf_left_label = ttk.Label(tf_table, text="Left")
    tf_left_label.grid(row=1, column=2)

    tfw_right = ttk.Frame(tf_table)
    tfw_right.grid(row=3, column=1, columnspan=2)
    myWeber = StringVar()
    wr_male = ttk.Radiobutton(tfw_right, variable=myWeber, text="Left", value="left")
    wr_male.grid(row=0, column=0)
    wr_female = ttk.Radiobutton(tfw_right, variable=myWeber, text="Right", value="right")
    wr_female.grid(row=0, column=1)
    wr_3 = ttk.Radiobutton(tfw_right, variable=myWeber, text="Inside", value="in")
    wr_3.grid(row=0, column=2)
    wr_5 = ttk.Radiobutton(tfw_right, variable=myWeber, text="Outside", value="out")
    wr_5.grid(row=0, column=3)


    '''
    SPEECH AUDIOMETRY
    '''

    sa_table = ttk.Frame(tables)
    sa_table.grid(row=0, column=2, padx=20)

    sa_right_sat = ttk.Entry(sa_table)
    sa_right_sat.grid(row=2, column=1, padx=5)
    sa_right_srt = ttk.Entry(sa_table)
    sa_right_srt.grid(row=2, column=2, padx=5)
    sa_right_wrs = ttk.Entry(sa_table)
    sa_right_wrs.grid(row=2, column=3, padx=5)
    sa_right_ulc = ttk.Entry(sa_table)
    sa_right_ulc.grid(row=2, column=4, padx=5)

    sa_left_sat = ttk.Entry(sa_table)
    sa_left_sat.grid(row=3, column=1, padx=5)
    sa_left_srt = ttk.Entry(sa_table)
    sa_left_srt.grid(row=3, column=2, padx=5)
    sa_left_wrs = ttk.Entry(sa_table)
    sa_left_wrs.grid(row=3, column=3, padx=5)
    sa_left_ulc = ttk.Entry(sa_table)
    sa_left_ulc.grid(row=3, column=4, padx=5)


    sa_right = ttk.Label(sa_table, text="Right")
    sa_right.grid(row=2, column=0)
    sa_left = ttk.Label(sa_table, text="Left")
    sa_left.grid(row=3, column=0)

    sa_sat_label = ttk.Label(sa_table, text="SAT\n(dB HL)", justify="center")
    sa_sat_label.grid(row=1, column=1)
    sa_srt_label = ttk.Label(sa_table, text="SRT\n(dB HL)", justify="center")
    sa_srt_label.grid(row=1, column=2)
    sa_wrs_label = ttk.Label(sa_table, text="WRS\n(%) @", justify="center")
    sa_wrs_label.grid(row=1, column=3)
    sa_ulc_label = ttk.Label(sa_table, text="ULC\n(dB HL)", justify="center")
    sa_ulc_label.grid(row=1, column=4)

    '''
    RIGHT EAR AND LEFT YEAR
    '''
    ears = ttk.Frame(window)
    ears.pack(padx=20)

    right_ear = ttk.Entry(ears, width=100)
    right_ear.grid(row=0, column=1, columnspan=7, sticky="we")

    def re_default():
        """
        Sets the default text for the right ear finding.

        Args:
            None

        Returns:
            None
        """
        right_ear.insert(0, "Hearing sensitivity within normal limits")
        pass

    def le_default():
        """
        Sets the default text for the left ear finding.

        Args:
            None

        Returns:
            None
        """
        left_ear.insert(0, "Hearing sensitivity within normal limits")
        pass

    left_ear = ttk.Entry(ears, width=100)
    left_ear.grid(row=1, column=1, columnspan=7, sticky="we")

    right_ear_label = ttk.Label(ears, text="Right Ear: ")
    right_ear_label.grid(row=0, column=0, padx=10, pady=10)

    left_ear_label = ttk.Label(ears, text="Left Ear: ")
    left_ear_label.grid(row=1, column=0, padx=10, pady=10)

    right_ear_def = ttk.Button(ears, text='default', command=re_default)
    right_ear_def.grid(row=0, column=8)
    
    left_ear_def = ttk.Button(ears,text="default", command=le_default)
    left_ear_def.grid(row=1, column=8)
    
    '''
    RECMMENDATIONS
    '''
    recc_frame = ttk.Frame(window)
    recc_frame.pack(padx=20)

    recc = ttk.Entry(recc_frame, width=100)
    recc.grid(row=0, column=1, columnspan=7, sticky="we")

    recc_label = ttk.Label(recc_frame, text="Recommendations : ")
    recc_label.grid(row=0, column=0, padx=10, pady=10)

    '''
    PTA
    '''
    pta_frame = ttk.Frame(window)
    pta_frame.pack(padx=20)

    left_pta = ttk.Entry(pta_frame, width=25)
    left_pta.grid(row=0, column=1)

    left_pta_label = ttk.Label(pta_frame, text="PTA Left: ")
    left_pta_label.grid(row=0, column=0, padx=10, pady=10)

    right_pta = ttk.Entry(pta_frame, width=25)
    right_pta.grid(row=0, column=3)

    right_pta_label = ttk.Label(pta_frame, text="PTA Right: ")
    right_pta_label.grid(row=0, column=2, padx=10, pady=10)


    from datetime import datetime

    curr_date = datetime.today().strftime('%Y-%m-%d')
    def getPta(points):
        """
        Calculates the Pure Tone Average (PTA) for both ears based on graph points.

        Args:
            points (dict): The dictionary of points on the graph.

        Returns:
            list: A list containing [Right PTA, Left PTA] as strings.
        """
        lPtaVal = 0
        rPtaVal = 0
        if len(points['red_triangle']) != 0:
            lpval = "red_triangle"
        else:
            lpval ="red_circle"

        if len(points['blue_square']) != 0:
            rpval = "blue_square"
        else:
            rpval ="blue_X"
        for i in points[lpval]:
            if (int(i[0]/13.5) == 10 or int(i[0]/13.5) == 14 or int(i[0]/13.5) == 18):
                lPtaVal += (-5 * -int(i[1]/13.5-2))
                print(i)
            pass
        for i in points[rpval]:
            if (int(i[0]/13.5) == 10 or int(i[0]/13.5) == 14 or int(i[0]/13.5) == 18):
                rPtaVal += (-5 * -int(i[1]/13.5-2))
            pass
        lPtaVal = lPtaVal/3
        rPtaVal = rPtaVal/3
        return [str(round(rPtaVal,2)), str(round(lPtaVal,2))]
        pass

    def submit_form():
        """
        Submits the form data to the database and generates a PDF report.
        Inserts a new record into the `cases` table.

        Args:
            None

        Returns:
            None
        """
        # take_ss()   
        with open('template/pdf.html', 'r') as f:
            html_file = f.read()
        html_file = html_file.replace('^name^', name.get())
        html_file = html_file.replace('^age^', age.get())
        html_file = html_file.replace('^gender^', myGender.get())
        formatted_date = str(curr_date)
        formatted_date = formatted_date.split('-')
        formatted_date = '/'.join(formatted_date[::-1])
        # html_file = html_file.replace('^date^',  str(curr_date))
        html_file = html_file.replace('^date^',  formatted_date)
        try:
            # cursor.execute('SELECT * FROM cases')
            html_file = html_file.replace('^case^', case_id.get())
        except:
            html_file = html_file.replace('^case^', case_id.get())
        html_file = html_file.replace('^complaints^', complaints.get())
        html_file = html_file.replace('^comments^', comments.get())
        html_file = html_file.replace('^r-oto^', oto_right.get())
        html_file = html_file.replace('^l-oto^', oto_left.get())
        html_file = html_file.replace('^r-rennie^', tfr_right.get())
        html_file = html_file.replace('^l-rennie^', tfr_left.get())
        if(myWeber.get() == "left"):
            html_file = html_file.replace('^r-weber^', "<div class='ar'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='ra'></div>")
        elif(myWeber.get() == "right"):
            html_file = html_file.replace('^r-weber^', "<div class='la'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='al'></div>")
        elif(myWeber.get() == "in"):
            html_file = html_file.replace('^r-weber^', "<div class='rain'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='lain'></div>")
        elif(myWeber.get() == "out"):
            html_file = html_file.replace('^r-weber^', "<div class='la'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='ra'></div>")
        if(left_pta.get() != ""):
            html_file = html_file.replace('^l-pta^', left_pta.get())
        else:
            html_file = html_file.replace('^l-pta^', getPta(points)[0])
        if(right_pta.get() != ""):
            html_file = html_file.replace('^r-pta^', right_pta.get())
        else:
            html_file = html_file.replace('^r-pta^', getPta(points)[0])
        html_file = html_file.replace('^r-sat^', sa_right_sat.get())
        html_file = html_file.replace('^l-sat^', sa_left_sat.get())
        html_file = html_file.replace('^r-srt^', sa_right_srt.get())
        html_file = html_file.replace('^l-srt^', sa_left_srt.get())
        html_file = html_file.replace('^r-wrs^', sa_right_wrs.get())
        html_file = html_file.replace('^l-wrs^', sa_left_wrs.get())
        html_file = html_file.replace('^r-ulc^', sa_right_wrs.get())
        html_file = html_file.replace('^l-ulc^', sa_left_wrs.get())
        html_file = html_file.replace('^right-ear^', right_ear.get())
        html_file = html_file.replace('^left-ear^', left_ear.get())
        html_file = html_file.replace('^reccomendations^', recc.get())
        html_file = html_file.replace('__', "<br />")
        with open('template/export.html', 'w') as f:
            f.write(html_file)
        insert_data_list = [name.get(),number.get(), age.get(), myGender.get(), case_id.get(), str(curr_date), complaints.get(), json.dumps(points), comments.get(), oto_right.get(), oto_left.get(), tfr_right.get(), tfr_left.get(), myWeber.get(), sa_right_sat.get(), sa_left_sat.get(), sa_right_srt.get(), sa_left_srt.get(), sa_right_wrs.get(), sa_left_wrs.get(), sa_right_ulc.get(), sa_left_ulc.get(), right_ear.get(), left_ear.get(), right_pta.get()]
        cursor.execute("INSERT INTO `cases`(`name`, `number`, `age`, `gender`, `case_id`, `date`, `complaints`, `graphs`, `comments`, `r-oto`, `l-oto`, `r-rennie`, `l-rennie`, `weber`, `r-sat`, `l-sat`, `r-srt`, `l-srt`, `r-wrs`, `l-wrs`, `r-ulc`, `l-ulc`, `right-ear`, `left-ear`, `recommendation`) VALUES (?, ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", insert_data_list)
        conn.commit()
        driver = webdriver.Chrome(service=service)
        driver.get(os.getcwd() + '\\template\\export.html')
        driver.maximize_window()
        driver.execute_script('window.print()')
    
    def update_form():
        """
        Updates the existing case data in the database and generates a PDF report.
        Updates the record in the `cases` table.

        Args:
            None

        Returns:
            None
        """
        # take_ss()   
        with open('template/pdf.html', 'r') as f:
            html_file = f.read()
        html_file = html_file.replace('^name^', name.get())
        html_file = html_file.replace('^age^', age.get())
        html_file = html_file.replace('^gender^', myGender.get())
        formatted_date = str(curr_date)
        formatted_date = formatted_date.split('-')
        formatted_date = '/'.join(formatted_date[::-1])
        # html_file = html_file.replace('^date^',  str(curr_date))
        html_file = html_file.replace('^date^', formatted_date)
        try:
            cursor.execute('SELECT * FROM cases')
            html_file = html_file.replace('^case^', str(cursor.lastrowid + 1))
        except:
            html_file = html_file.replace('^case^', case_id.get())
        html_file = html_file.replace('^complaints^', complaints.get())
        html_file = html_file.replace('^comments^', comments.get())
        html_file = html_file.replace('^r-oto^', oto_right.get())
        html_file = html_file.replace('^l-oto^', oto_left.get())
        html_file = html_file.replace('^r-rennie^', tfr_right.get())
        html_file = html_file.replace('^l-rennie^', tfr_left.get())
        if(myWeber.get() == "left"):
            html_file = html_file.replace('^r-weber^', "<div class='ar'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='ra'></div>")
        elif(myWeber.get() == "right"):
            html_file = html_file.replace('^r-weber^', "<div class='la'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='al'></div>")
        elif(myWeber.get() == "in"):
            html_file = html_file.replace('^r-weber^', "<div class='rain'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='lain'></div>")
        elif(myWeber.get() == "out"):
            html_file = html_file.replace('^r-weber^', "<div class='la'></div>")
            html_file = html_file.replace('^l-weber^', "<div class='ra'></div>")
        html_file = html_file.replace('^r-sat^', sa_right_sat.get())
        html_file = html_file.replace('^l-sat^', sa_left_sat.get())
        if(left_pta.get() != ""):
            html_file = html_file.replace('^l-pta^', left_pta.get())
        else:
            html_file = html_file.replace('^l-pta^', getPta(points)[0])
        if(right_pta.get() != ""):
            html_file = html_file.replace('^r-pta^', right_pta.get())
        else:
            html_file = html_file.replace('^r-pta^', getPta(points)[0])
        html_file = html_file.replace('^r-srt^', sa_right_srt.get())
        html_file = html_file.replace('^l-srt^', sa_left_srt.get())
        html_file = html_file.replace('^r-wrs^', sa_right_wrs.get())
        html_file = html_file.replace('^l-wrs^', sa_left_wrs.get())
        html_file = html_file.replace('^r-ulc^', sa_right_wrs.get())
        html_file = html_file.replace('^l-ulc^', sa_left_wrs.get())
        html_file = html_file.replace('^right-ear^', right_ear.get())
        html_file = html_file.replace('^left-ear^', left_ear.get())
        html_file = html_file.replace('^reccomendations^', recc.get())
        with open('template/export.html', 'w') as f:
            f.write(html_file)
        insert_data_list = [name.get(), number.get(), age.get(), myGender.get(), case_id.get(), str(curr_date), complaints.get(), json.dumps(points), comments.get(), oto_right.get(), oto_left.get(), tfr_right.get(), tfr_left.get(), myWeber.get(), sa_right_sat.get(), sa_left_sat.get(), sa_right_srt.get(), sa_left_srt.get(), sa_right_wrs.get(), sa_left_wrs.get(), sa_right_ulc.get(), sa_left_ulc.get(), right_ear.get(), left_ear.get(), right_pta.get(), the_case[0]]
        cursor.execute("UPDATE `cases` SET `name` = ?, `number` = ?, `age` = ?, `gender` = ?, `case_id` = ?, `date` = ?, `complaints` = ?, `graphs` = ?, `comments` = ?, `r-oto` = ?, `l-oto` = ?, `r-rennie` = ?, `l-rennie` = ?, `weber` = ?, `r-sat` = ?, `l-sat` = ?, `r-srt` = ?, `l-srt` = ?, `r-wrs` = ?, `l-wrs` = ?, `r-ulc` = ?, `l-ulc` = ?, `right-ear` = ?, `left-ear` = ?, `recommendation` = ? WHERE `case_id` = ?", insert_data_list)
        conn.commit()
        driver = webdriver.Chrome(service=service)
        driver.get(os.getcwd() + '\\template\\export.html')
        driver.maximize_window()
        driver.execute_script('window.print()')
        pass

    submit = ttk.Frame(window)
    submit.pack(padx=20)

    if opened:
        update_btn = Button(submit, text="Update", command=update_form)
        update_btn.grid(row=0, column=0, padx=10, pady=10)
    else:
        submit_btn = Button(submit, text="Submit", command=submit_form)
        submit_btn.grid(row=0, column=0, padx=10, pady=10)



    # For Opened Cases
    if opened:
        # print(the_case)
        # case_no.insert(0, the_case[0])
        name.insert(0, the_case[1])
        number.insert(0,the_case[2])
        age.insert(0, the_case[3])
        myGender.set(the_case[4])
        complaints.insert(0, the_case[7])
        comments.insert(0, the_case[9])
        oto_right.insert(0, the_case[10])
        oto_left.insert(0, the_case[11])
        tfr_right.insert(0, the_case[12])
        tfr_left.insert(0, the_case[13])
        myWeber.set(the_case[14])
        sa_right_sat.insert(0, the_case[15])
        sa_left_sat.insert(0, the_case[16])
        sa_right_srt.insert(0, the_case[17])
        sa_left_srt.insert(0, the_case[18])
        sa_right_wrs.insert(0, the_case[19])
        sa_left_wrs.insert(0, the_case[20])
        sa_right_wrs.insert(0, the_case[21])
        sa_left_wrs.insert(0, the_case[22])
        right_ear.insert(0, the_case[23])
        left_ear.insert(0, the_case[24])
        right_pta.insert(0, the_case[25])

        getPta(points)
        
    for arg in points.keys():
        for p in points[arg]:
            if 'red' in arg:
                le_evn_opened(arg, p)
            elif 'blue' in arg:
                re_evn_opened(arg, p)
    le_create_graph_lines()
    re_create_graph_lines()

    window.mainloop()

if __name__ == "__main__":
    MainWindow()

cursor.close()
conn.close()
