number= int(input('input your number'))

digits = len(str(number))

result_number=0

temp=number
while temp > 0 :
    digit=temp%10
    result_number+= digit**digits
    temp//=10

if result_number ==number:
    print(number,'number is and armstrong number')
else:
    print(number,'The number is not an armstong number')