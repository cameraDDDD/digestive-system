---
tags: [C语言]
date: 2026-07-29
source: ""
status: 大便
---

# C语言函数库
[toc]



----------------------------------**优雅类**--------------------------------------------

## 读取字符串

> 如果只读到**换行符**,返回NULL.
> 把读入的换行符都**转换**成结束符.
> 如果字符数量超出n的范围,**清空缓冲区**.                                                                                                                                                                                 

```c
char * my_gets(char * s, int n)
{
	char * sp;
	int index = 0;
	sp = fgets(s, n, stdin);
	if(*sp == '\n'){
		*sp='\0';
		return NULL;
	}
	if (sp)
	{
		while (s[index] != '\n' && s[index] != '\0')
			index++;
		if (s[index] == '\n')
			s[index] = '\0';
//如果字符串结尾没有换行符,代表字符串溢出,缓冲区仍残留有字符.		
        else
			while (getchar() != '\n')
				continue;
	}
	return sp;
}
```



## 求三个数最大值

```c
int max(int a,int b,int c) {  
	int d=(a>b)?a:b;  
	return (d>c)?d:c;   
} 
```

## 交换

```c
void swap(int *x,int *y){
   *x^=*y^=*x^=*y;
 }//两个地址指向同一个值时不能用
void swap(int *a,int *b){
	int temp=*b;
	*b=*a;
	*a=temp;
}//这个可以
```



----------------------------------**数学类**--------------------------------------------



## 判断一个数是不是完美平方数(n*n)

```c
int if_square(int n){
    int s=sqrt(n);
    if(s*s==n)
        return 1;
    return 0;
}
```


## 判断一个数是否是质数 

```c
int if_prime(int n){
	if(n<=1)
		return 0;
	for(int i=2;i<=sqrt(n);i++){
		if(n%i==0)
			return 0;
	}
	return 1;
}
```

## 不可名状的排序

```c++
#include<algorithm>
	std::sort(nums,nums+n);//不包括nums+n,bao
```



## 冒泡排序

```c
void sort(int *nums,int n){
	for(int i=1;i<n;i++){
		for(int j=0;j<n-i;j++){
			if(nums[j]>nums[j+1])
				swap(&nums[j],&nums[j+1]);
		}
	}
}
```

## 选择排序

```c
void sort(int nums[],int n){
   for(int i=1;i<n;i++){
     int base=nums[i],j=i-1;
     while(nums[j]>base&&j>=0){
       nums[j+1]=nums[j];
       j--;
     }
     nums[j+1]=base;
   }  
 }
```
从下标为1开始排(无需base)
```c
void sort(int nums[], int n) { 
	for (int i = 2; i <= n; i++) { 
		nums[0] = nums[i]; 
		for (int j = i - 1; nums[j] > nums[0]; j--) 
			r[j + 1] = r[j]; 
		r[j + 1] = r[0]; 
	} 
} 
```

## 快速排序

```c
void quicksort(int left,int right){
	if(left>=right){
		return;
	}
	int i=left,j=right;
	int benchmark=nums[left];//benchmark可以在数组里随意选择，但是要和nums[left]交换
	while(i!=j){
		while(nums[j]>=benchmark&&j>i){
			j--;
		}
		while(nums[i]<=benchmark&&i<j){
			i++;
		}
	swap(nums+j,nums+i);
	}
	swap(nums+left,nums+j);
	quicksort(left,j-1);
	quicksort(j+1,right);
}
```





------------------------------------**复杂**--------------------------------------------




## 蔡勒公式计算星期几 

```c
 int zellerCongruence(int year,int month,int day){  
    if (month==1||month==2){  
        month+=12;  
        year-=1;  
    }  
    int q=day;  
    int m=month;  
    int k=year%100;  
    int j=year/100;  
    int h=(q+(13*(m+1))/5+k+k/4+j/4+5*j)%7;  
    return h+1;  
} 
```

## 计算最大公约数（GCD）

```c
int gcd(int a,int b){while(b!=0){
	int temp=b;
	b=a%b;
	a=temp;      
	}      
	return a;
} 
```
## 计算最小公倍数（LCM）
```c
int lcm(int a,int b){return (a/gcd(a,b))*b;}
```

## 阶乘函数
```c
unsigned long long factorial(int n) {  
	if (n==0) {  
	return 1;  
	}
	else {  
	return n*factorial(n-1);  
	}
}
```

  ## 判断年份是否为闰年(leap year)

```c
int if_leap_year(int n){
	if (n%100==0){
		if (n%400==0){
			return 1;
		}else{
			return 0;
		}
	}else{
		if (n%4==0){     
			return 1;
		}else{
			return 0;
		}
	}
}
```

## 反转数字的绝妙算法
```c
int reverse(int x){
    int revertedNumber;
	while (x > 0) {
		revertedNumber = revertedNumber * 10 + x % 10;
			x /= 10;
		}
		return revertedNumber;
}
```

## 组合数

```c
int combination(int n, int k) {
    if (k==0 || k==n) {
        return 1;      
    }      
    return combination(n-1, k-1)+combination(n-1, k);  
}
```

-----------------------------------其它---------------------------------------------

##  改进版的`fgets`函数

```c
char * s_gets(char * st,int n){
	char * find;
	fgets(st,n,stdin);
	if(st!=NULL){
		find=strchr(st,'\n');//查找换行符
		if(find!=NULL){
			*find='\0';//把换行符删掉
		}else{
			while(getchar()!='\n')//字符溢出就清空缓冲区
				continue;
		}	
	}
	return st;
}
```

