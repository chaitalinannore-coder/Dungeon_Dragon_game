import map
import os

inventory=[]
CurrentRoom="Boss Room"

rooms={
    "Hall" : {
        "east":"Boss Room",
        "item":"candle"
    },
    "kitchen" : {
        "south" : "Boss Room",
        "east" : "library",
        "item":"chainsaw"
        
    },
    "Basement" : {
        "east" : "Prison Cell",
        "north" : "Boss Room",
        "item":["hammer","Dragon"]
    },
    "Garden" : {
        "west" :"Boss Room",
        "north" :"Library",
        "south" :"Prison Cell",
        "item":"rusty sword"


    },
    "Library" : {
        "west" :"kitchen",
        "south" :"Garden",
        "item":"potion"

    },
    "Prison Cell" :{
        "north" :"Garden",
        "west" : "Basement",
        "item" :"key"

    },
    "Boss Room":{
        "north":"kitchen",
        "south":"Basement",
        "west":"Hall",
        "east":"Garden",
        "item":"food"

    }
}
def showinstruction():
    print("LET'S BEGIN THE GAME")
    print('''
==================================================
COMMANDS:
          go [direction]
          get [item]
          
INSTRUCTION:
          In Order To Win You Have to Kill Dragon And Get Necesessary Items Like:
          1) treasure chest
          2)potion
          3)key
          Also You Can Only Escape Through Garden
          
          ''')
showinstruction()


def status():
    print("--------------")
    print(f"Current Room:{CurrentRoom}")
    print(f"Inventory:{inventory}")

    if "item" in rooms[CurrentRoom]:
        room_item=rooms[CurrentRoom]["item"]
        print(f"you see a {room_item}!")


#print(f"i am in the{CurrentRoom}")
directions=rooms[CurrentRoom]["north"]
CurrentRoom=directions
print("I am NOW in the ",CurrentRoom)

while True:
    status()
    move=input(">")
    move=move.split(" ",1)
    os.system("clear")
    if move[0] == "get":
        if move[1] ==rooms[CurrentRoom]["item"]:
            print(f"you got a {move[1]}!")
            inventory.append(move[1])
            rooms[CurrentRoom]["item"]=""
        else:
            print(f"you don't see {move[1]} here!")
    if move[0] == "go":
        if move[1] in rooms[CurrentRoom]:
            CurrentRoom=rooms[CurrentRoom][move[1]]
            print(f"you are now in the {CurrentRoom}!")

        #else:
        #   print(f"you can't go {move[1]}!")
        # VICTORY CONDITION 

    if "rusty sword" in inventory and CurrentRoom =="Basement":
        print("YOU KILLED THE DRAGON!!!")
        inventory.append("treasure chest")
        print("you got treasure chest!!!")
    if CurrentRoom=="Basement" and "rusty sword" not in inventory:
        print("!!!!DRAGON ATE YOU ALIVE!!!!")
        print("THE END")
        break
    if "key" in inventory and "potion" in inventory and "treasure chest" in inventory and CurrentRoom =="Garden":
        print("YOU HAVE SUCCESSFULLY ESCAPED FROM DUNGEON!!!!")
        break






    


