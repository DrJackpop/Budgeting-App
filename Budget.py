class Category:
    def __init__(self,category):
        self.category=category
        self.ledger=[]

    
    def get_balance(self):
        am=0
        for i in self.ledger : 
            am+=i['amount']
        return am

    def check_funds(self,amt):
        if amt>self.get_balance() : 
            return False
        return True
    def __str__(self) : 
        length=len(self.category)
        out=''
        for i in range(15-length//2) :
            out+='*'
        out+=self.category
        if length%2==0 : 
            out+='*'
        for i in range(14-length//2) : 
            out+='*'
        out+='\n'
        for l in self.ledger : 
            des=' '
            des=l['description']
            if len(des)>23 : 
                des=des[:23]+""
            out+=des
            for i in range(30-min([len('{:.2f}'.format(l['amount'])),7])-len(des)) :
                out+=' '
            out+='{:.2f}'.format(l['amount'])[:7]+'\n'
        out+="Total: "+'{:.2f}'.format(self.get_balance())+'\n\n'
        return out.strip()
    def deposit(self,amt,description=''):
        self.ledger.append({'amount': amt,'description':description})

    def withdraw(self,amt,description=''):
        if self.check_funds(amt):
            self.ledger.append({'amount':-amt,'description':description})
            return True
        return False

    def transfer(self,amt,bud):
        if self.check_funds(amt) : 
            self.withdraw(amt,f'Transfer to {bud.category}')
            bud.deposit(amt,f'Transfer from {self.category}')
            return True
        return False
def expendeture(obj) : 
    lst=obj.ledger
    amt=0
    for l in lst : 
        if l['amount']<0 : 
            amt-=l['amount']
    return amt
def create_spend_chart(categories):
    cat=[]
    if len(categories)>4:
        categories=categories[:4]
    l=0
    for category in categories:
        cat.append(expendeture(category))
        if l<len(category.category) : 
            l=len(category.category)
    cat = [round(100*i/sum(cat)) for i in cat]
    out='Percentage spent by category\n'
    for i in range(100,-1,-10) : 
        if i!=100 :
            out+=' '
        if i==0 : 
            out+=' '
        out+=str(i)+'| '
        for index,category in enumerate(categories) : 
            if cat[index]>=i : 
                out+='o  '
            else : 
                out+='   '
        out+='\n'
    out+='    -'
    for i in range(len(cat)) : 
        out+='---'
    out+='\n'
    for i in range(l) : 
        out+='     '
        for j in range(len(categories)) : 
            if len(categories[j].category)>i : 
                out+=categories[j].category[i]+'  '
            else :
                out+='   '
        out+='\n'
    return out.strip()+"  "
