
List1=[]
while True:
    print('Welcome to to do list app!\n 1.add a task \n 2.remove a task \n 3.view tasks \n 4.close the app \n 5.Edit a task ')
    number=input('choose a number(1-4) ')

    if number=='1':
        task1=input('what do you want to add? ')
        List1.append(task1)
        print('youre task is in the list!\n')

    elif number=='2':
        task2=input('wich task do you wanna remove? ')
        if task2 in List1:
            List1.remove(task2)
            print('task has been removed\n')
        else:
            print('task does not exist\n')

    elif number=='3':
        if len(List1)==0:
            print('no tasks avalieble\n')
        else:
            for list in List1:
                print(list)

    elif number=='4':
        print('good day!\n')
        break

    elif number=='5':
        task3=input('wich task whould you like to edit? ')
        if task3.isdigit():
            index=int(task3)-1
            if index>=0 and index<len(List1):
                newtask=input('what whold you like youre new task to be? ')
                task3[index]=newtask
                print('task has been updated ')

        else:
            print('invalid task number')

     
       

    else:
        print('pls chose a number from 1 to 4 \n')

