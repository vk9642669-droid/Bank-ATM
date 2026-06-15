count =0
total = 0
num_count = 0
while count <5:
    num = int(input("enter number(negative skip):"))
    count +=1
    if num <0:
        continue
    total+=1
    num_count +=1
    average = total/num_count if num_count > 0 else 0
    print(f"Average:{average}")