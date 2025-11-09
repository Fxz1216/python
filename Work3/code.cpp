#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
int partition(vector<int>& arr,int low,int high){
    int pivot = arr[low];
    int left = low;
    int right = high;
    while(left < right){
        while(left<right&&arr[left]<=pivot){
            left++;
        }
        while(left<right&&arr[right]>=pivot){
            right--;
        }
        if(left<right){
            swap(arr[left],arr[right]);
        }
    }
    swap(arr[low],arr[left]);
    return left;
}
void quicksort(vector<int>& arr,int low,int high){
    if(low<high){
        int pivot_pos=partition(arr,low,high);
        quicksort(arr,pivot_pos+1,high);
        quicksort(arr,low,pivot_pos-1);
    }
}
int main(){
    int n;
    cin>>n;
    vector<int> A(n);
    for(int i=0;i<n;i++){
        cin>>A[i];
    }
    quicksort(A,0,n-1);
    int k=n/2;
    vector<int> A1,A2;
    int S1=0,S2=0;
    for(int i=0;i<n;i++){
        if(i<k){
            A1.push_back(A[i]);
            S1+=A[i];
        }
        else{
            A2.push_back(A[i]);
            S2+=A[i];
        }
    }
    cout<<"A1"<<A1.size()<<"个元素"<<endl;
    cout<<"A2"<<A2.size()<<"个元素"<<endl;
    cout<<"S2-S1="<<S2-S1<<endl;
    return 0;
}