def main():
    """This is the main function"""
    print("How this works is, there are two axes on a graph, the x and y. The x-axis is 9 long (from 0 to 9) "
          "and the y-axis is 8 tall (from 0 to 8). You will input a height 9 times. "
          "The index of your input determines where on the x-axis your bar will be placed. "
          "For example, the third input corresponds to x=2. "
          "Then, after you input all the heights, the program will find the two bars that form the largest "
          "area between them, based on how tall and how far apart they are.")

    bars=[]  # list of bars

    print("\nAdd 9 bars to the graph.")

    for i in range(9):
        while True:
            try:
                line_add=int(input(f"Enter a height between 1 and 8 for bar #{i+1}: "))
                if 1<=line_add<=8:
                    bars.append(line_add)
                    break
                else:
                    print("Height must be between 1 and 8. Try again.")

            except ValueError:
                print("Invalid input. Please enter a number.")

    max_area=0
    bar1_index=0
    bar2_index=0

    for i in range(len(bars)):
        for j in range(i+1, len(bars)):
            height=min(bars[i], bars[j])
            width=j-i
            area=height*width

            if area>max_area:
                max_area=area
                bar1_index=i
                bar2_index=j

    print("\nResults:")
    print(f"The two bars chosen are bar #{bar1_index+1} (height {bars[bar1_index]}) "
          f"and bar #{bar2_index+1} (height {bars[bar2_index]}).")
    print(f"The water between them is {max_area}.")

if __name__=="__main__":
    main()
