#include<iostream>
using namespace std;
int main(){
    int ch;
    string food_item[11];
    food_item[0]="pizza       ";
    food_item[1]="burger      ";
    food_item[2]="dosa        ";
    food_item[3]="biriyani    ";
    food_item[4]="chips       ";
    food_item[5]="coldrink    ";
    food_item[6]="cold coffee ";
    food_item[7]="french fries";
    food_item[8]="dal makhni  ";
    food_item[9]="patties    ";
    food_item[10]="popcorn    ";
    
    int food_price[11];
    int item;
    
    food_price[0]=150;
    food_price[1]=50;
    food_price[2]=70;
    food_price[3]=65;
    food_price[4]=25;
    food_price[5]=35;
    food_price[6]=40;
    food_price[7]=45;
    food_price[8]=82;
    food_price[9]=44;
    food_price[10]=55;
    cout<<"enter the times :";
    cin>>item;
    int n=0;
    do {
        
        cout <<"---------menu---------"<<endl;
        for (int i=0; i<11; i++){
            cout << i+1 <<"."<<food_item[i]<<"         "<<food_price[i]<<endl;    
        } 
        cout<<"enter the choice :";
        cin>>ch;
        
        if (ch>=1 && ch<=11){
            cout<<"\n"<<"great you choose :"<<food_item[ch-1]<<endl<<"price :"<<food_price[ch-1]<<endl;
            n++;    
            cout<<endl;    
            
            
        }
        else{
            cout<<"enter a right choice !";
        }
    }
    while (n<item);

    

}