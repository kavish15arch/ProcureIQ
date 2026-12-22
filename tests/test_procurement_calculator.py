from src.procurement_calculator import procurement_calculator

def test_buy_now():

    result = procurement_calculator(
        55, 60, 100000, 0.02, 2
    )

    assert result["Total Current Cost"] == 5720000

    assert result["Total Later Cost"] == 6000000

    assert result["Potential Savings"] == 280000

    assert result["Decision"] == ' Buy Now '

def test_buy_later():
    result=procurement_calculator(220,210,30000,0.015,2)

    assert result['Total Current Cost'] == 6798000

    assert result['Total Later Cost'] == 6300000

    assert result['Potential Savings'] == 498000

    assert result['Decision'] == " Buy Later"

def test_total_equal_cost():
    result=procurement_calculator(100,104,1000,0.02,2)

    assert result['Total Current Cost'] == 104000
    
    assert result['Total Later Cost'] == 104000
    
    assert result['Potential Savings'] == 0
    
    assert result['Decision'] == "Both conditions are equally suitable"

def test_zero_holding_cost():
    result=procurement_calculator(50,60,1000,0,2)

    assert result['Total Current Cost'] == 50000
        
    assert result['Total Later Cost'] == 60000
        
    assert result['Potential Savings'] == 10000
        
    assert result['Decision'] == " Buy Now "

def test_zero_months():
    result=procurement_calculator(50,60,1000,0.02,0)

    
    
    assert result['Total Current Cost'] == 50000
            
    assert result['Total Later Cost'] == 60000
            
    assert result['Potential Savings'] == 10000
            
    assert result['Decision'] == " Buy Now "

    

