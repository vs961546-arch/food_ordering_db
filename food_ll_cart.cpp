#include<iostream>
#include<cstdlib>
#define null 0
using namespace std;
class Node{
    public:
    int food_id;
    int quantity;
    Node *next;

    Node (int id,int qty){
    food_id=id;
        quantity=qty;
        next= nullptr;
    }

};

int main(){
    int ch,qty,id,loc;
    Node *head=nullptr;
    Node *temp=nullptr;
    Node *locp=nullptr;
    
    do {
        cout<<"1.add food item in cart"<<"\n";
        cout<<"2.display the cart"<<"\n";
        cout<<"3.delete item"<<"\n";
        cout<<"4.calculate total"<<"\n";
        cout<<"5.exit"<<"\n";
        cout<<"enter the choice :";
        cin>>ch;
        
        
        switch (ch){
            case 1:
            //insertion 
            if (head == nullptr ){
                cout<<"enter the food item"<<"\n";
                cin>>id;
                cout<<"enter the food quantity"<<"\n";
                cin>>qty;
                Node* newn=new Node(id,qty);
                head=newn;
                //cout << "overflow";
            }
            else {
                temp=head;
                // head=newn;
                
                //Node* newn=new Node(id,qty);
                
                cout<<"enter the food item"<<"\n";
                cin>>id;
                cout<<"enter the food quantity"<<"\n";
                cin>>qty;
                Node *newn= new Node (id,qty);
                while (temp->next!=null){
                    temp=temp->next;
                }
                temp->next=newn;
                
            }
            break;
            
            case 2:
            //display
            temp=head;
            while (temp!=null){
                cout<<temp->food_id<<"\n";
                cout<<temp->quantity<<"\n";
               temp=temp->next;
            }
            break;
            
            //deletion
            case 3:
            cout<<"enter which item you want to delete :";
            cin>>loc;
            temp=head;
        
            while (temp!=nullptr && temp->food_id==loc){
                locp=temp;
                head=temp->next;
               locp->next=temp->next;
                delete temp;
               
            }
            break;
            
            case 4:
            //calc total
//            cout<<"exited";

            break;
            
            case 5:
            cout<<"exited";
            cout<<"exited";
            break;
            
            default :
            cout<<"enter the right choice "<<"\n";
            break;
    }
    }
        while (ch!=5);
        return 0;
    

}