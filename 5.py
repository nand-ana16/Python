#5. Create a list of colours from comma-separated colour names entered by user. Display first and last colours. Create another list of colours. Display all colours from color-list1 not contained in color-list2.

color_list1 = input("Enter colors: ").split(',')
color_list1 = [color.strip() for color in color_list1]
print("First color:", color_list1[0])
print("Last color:", color_list1[-1])
color_list2 = input("Enter other set of colours: ").split(',')
color_list2 = [color.strip() for color in color_list2]
diff_colors = [color for color in color_list1 if color not in color_list2]
print("Colors in list1 not in list2:", diff_colors)

