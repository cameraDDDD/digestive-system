# Day1



## 任务

+ [x] 学习基本的输入(Scanner类)

+ [x] 学习java中数组的动态声明(变长数组)

## 概念

+ [x] `@Override`注解

## 练习

+ [x] 输入半径,计算圆的周长
+ [x] 实现数组反转
+ [x] 实现冒泡排序(Hello 算法中可找答案)

## 总结

+ [java中的输入](.../归档/java/java输入.md)是借助Scanner方法,依靠不同的构造方法读取不同来源的输入,不同的Scanner方法读取不同的数据类型

+ 动态声明数组用`int[] number=new int[100];`

+ `@Override`注解用于标记某个方法重写了其超类(父类或接口)中的方法,用法如下

  ```java
  class Parent {
      public void display() {
          System.out.println("Parent display");
      }
  }
  
  class Child extends Parent {
      @Override
      public void display() {
          System.out.println("Child display");
      }
  }
  ```

  这个注解旨在提醒编译器,它不是必须的

## 练习答案

+ ```java
  import java.util.Scanner;
  public class Day1_1 {
      public static void main(String[] args) {
          final double Pi=3.1415926;
          Scanner scanner =new Scanner(System.in);//这是一个构造方法,构造了从键盘读入的scanner
          int r=scanner.nextInt();
          System.out.println("圆的半径是:"+r);
          System.out.println("圆的周长是:"+r*r*Pi);
          scanner.close();
      }
  }
  ```

+ ```java
  public class Arreverse {
      static int[] a={1,2,3,4,5,6};
      public static void reverse(){
          for(int i=0; i<a.length/2; i++) {
              int n=a[i];
              a[i]=a[5-i];
              a[5-i]=n;
          }
      }
      public static void printa(){
          for(int i=0; i<a.length; i++) {
              System.out.println(a[i]);
          }
      }
      public static void main(String[] args) {
          Arreverse.printa();
          Arreverse.reverse();
          Arreverse.printa();
      }
  }
  ```

+ ```java
  public class Bubble {
      static int[] num=new int[]{9,7,1,3,4,3,9,2,7};
          /* 冒泡排序 */
          static void bubbleSort(int[] nums) {
              // 外循环：未排序区间为 [0, i]
              for (int i = nums.length - 1; i > 0; i--) {
                  // 内循环：将未排序区间 [0, i] 中的最大元素交换至该区间的最右端
                  for (int j = 0; j < i; j++) {
                      if (nums[j] > nums[j + 1]) {
                         // 交换 nums[j] 与 nums[j + 1]
                          int tmp = nums[j];
                          nums[j] = nums[j + 1];
                          nums[j + 1] = tmp;
                      }
                  }
              }
          }
          public static void reverse(int[] a){
              for(int i=0; i<a.length/2; i++) {
                  int n=a[i];
                  a[i]=a[5-i];
                  a[5-i]=n;
              }
          }
          public static void printa(int[] a){
              for(int i=0; i<a.length; i++) {
                  System.out.print(a[i]+" ");
              }
          }
          public static void main(String[] args){
              printa(num);
              System.out.println(" ");
              bubbleSort(num);
              printa(num);
      }
  }
  
  ```

