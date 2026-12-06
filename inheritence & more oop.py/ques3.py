# create a class employee and add properties to it
# write a methode salaryafterincrement with a @property decorator with a setter which chnages the value of increement based on the salary
class employee:
    salary=243
    Increment=20
    @property
    def SalaryAfterIncrement(self):
        return (self.salary + self.salary * (self.Increment / 100))
    
    @SalaryAfterIncrement.setter
    def SalaryAfterIncrement(self,salary):
        
    #calculate increment based on the new salary and old salary
    #new salary= old salary *(1+increment/100)
        #((new salary/old salary)-1)*100=increment
         
        self.Increment=((salary/self.salary)-1)*100
    
e=employee()    

# print(e.SalaryAfterIncrement)
e.SalaryAfterIncrement=291.6
print(e.Increment)