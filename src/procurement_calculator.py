import math


def get_positive_values(message,allow_zero=False,allow_whole_no=False):
  
  while True:
    try:
      value=float(input(message))

      if not  math.isfinite(value):
        print('Enter a finite value ')
        continue

      if value <0 or (value==0 and not allow_zero):
        print('Enter a valid value which is positive ')
        continue

      if allow_whole_no and not value.is_integer():
        print('Enter a integer')
        continue


      return value

      

     

    except ValueError:
      print('Enter a valid value')















def procurement_calculator(current_price, future_price,quantity_req,holding_cost,no_of_months):
    
    current_purchase_cost=current_price*quantity_req
    inventory_cost=current_purchase_cost*holding_cost*no_of_months
    total_current_cost= current_purchase_cost + inventory_cost

    total_later_cost=future_price *quantity_req

    potential_savings= total_current_cost - total_later_cost

    if potential_savings > 0:
     decision= " Buy Later"

    elif potential_savings < 0:
     decision= " Buy Now "

    else:
        decision="Both conditions are equally suitable"

    
    results= {
      'Total Current Cost': total_current_cost,
      'Total Later Cost':total_later_cost,
      'Potential Savings':abs(potential_savings),
      'Decision': decision
    }
    return results


def main():

    current_price = get_positive_values(
        "Enter current material price (Rs./kg): "
    )

    future_price = get_positive_values(
        "Enter expected material price (Rs./kg): "
    )

    quantity_required = get_positive_values(
        "Enter required quantity (kg): "
    )

    holding_cost = get_positive_values(
        "Enter monthly holding cost (%): ",
        allow_zero=True
    ) / 100

    no_of_months = get_positive_values(
        "Enter number of months: ",
        allow_zero=True,
        whole_number=True
    )

    result = procurement_calculator(
        current_price=current_price,
        future_price=future_price,
        quantity_req=quantity_required,
        holding_cost=holding_cost,
        no_of_months=no_of_months
    )

    for key, value in result.items():
      print(f"{key}: {value}")

if __name__ == "__main__":
    main()

    
