class Solution {
public:
    bool isPalindrome(int x) 
    {
         int r,n=0,y;
          y=x;
          if(y<0||y%10==0&&y!=0)
          {
            return false;
          }
        while(y>n)
        {
            r=y%10;
            n=(n*10)+r;
            y/=10;
        }
        return y==n||y==n/10;
        
    }
};