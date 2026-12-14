import json
import math
with open("Milestone1_input.json","r") as file:
    data=json.load(file)

height=[]
width=[]
careareas=[]
coordinates=[]
sides=[]
radius=[]
i,j,k=0,0,0


def get_coordinates(data):
    for id in data:
        careareas.append(id['care_areas'])
        sides.append(id['side'])
    for ca_id in careareas:
        for xy in ca_id:
            pair=[xy[0],xy[1]]
            coordinates.append(pair)
            height.append(xy[2])
            width.append(xy[3])

def find_radius():
    i=0
    j=0
    k=0

    prev_x,prev_y=0,0
    for k in range(len(coordinates)):
        x=coordinates[k][0]
        y=coordinates[k][1]
        while x<=width[k]:
            prev_x=x
            while y<=height[k]:
                prev_y=y
                radius.append([x,y])
                
                y=prev_y+((math.sqrt(3)*sides[i])/2)
                i+=1
            
            x=prev_x+sides[i]
            j+=1
        x_form=x_form+sides[i]
        y_form=y_form+((math.sqrt(3)*sides[i])/2) 

get_coordinates(data)
find_radius()
output=json.dumps(radius)
print(output)
