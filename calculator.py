#calculator in python
memory=[]
def calc(fnum,op,snum):
    match op:
        case "^"|"**":
            return fnum**snum
        case "÷"|"/":
            return fnum/snum
        case "×"|"*":
            return fnum*snum
        case "+":
            return fnum+snum
        case "-":
            return fnum-snum
        case _:
            return f"invalid {op} operator"
          
def pushmemory(first,op,second,res):
    memory.append(f"{first}{op}{second}={res}")
  
print("🧮 simple calculator")    
print("1.calc\n2.exit\n3.memory")
print('📝 Did you understand?:\n★-calc enter while loop start and exit enter while loop stop-★\n​options in ("exit","2") / options in ("calc","1")\n')
while True:
    options=input("Enter which option you select:").lower().strip()
    try:
        if options=="exit" or options=="2":
            print("okay bye!")
            break
        elif options=="calc" or options=="1":
            fnum=input("Enter first number:").strip()
            op=input("Enter operator like-[+-×÷^] or [+-*/**]:").strip()
            snum=input("Enter second number:").strip()
            if "." in fnum or "." in snum:
                res=calc(float(fnum),op,float(snum))
                print("Result:",res)
                pushmemory(fnum,op,snum,res)
            else:
                res=calc(int(fnum),op,int(snum))
                print("Result:",res)
                pushmemory(fnum,op,snum,res)
        elif options=="memory" or options=="3":
            if len(memory)>=1:
                print("1.see\n2.clear")
                user=input("Enter see or clear:").lower().strip()
                if user=="see" or user=="1":
                    for x in range(len(memory)):
                        print(memory[x])
                elif user=="clear" or user=="2":
                    memory.clear()
                    print("sucessfully all data clear!")
                else:
                    print("valid for see and clear")
            else:
                print("no yet memory")
        else:
            print("choose correct option")
    except ValueError:
        print("invalid values,please try again!")
    except ZeroDivisionError:
        print("Error")
