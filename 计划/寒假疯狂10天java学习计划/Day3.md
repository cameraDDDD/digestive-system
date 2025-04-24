# Day3



## 任务

+ [x] 掌握 `try-catch-finally` 和 `throws` 的使用
+ [x] 熟悉常见异常类型（如 `NullPointerException`、`IOException`）

## 练习

+ [x] 检查用户输入的邮箱是否包含 `@` 符号,在测试类中抛出并捕获该异常

## 总结

+ 执行try中的代码块发生异常时,执行catch中的代码块
+ try和catch一般成对出现
+ 无论try的结果如何,finally允许在try完后执行代码
+ throw关键字允许抛出指定的异常,并自定义错误提示,如`throw new ArithmeticException("Access denied - You must be at least 18 years old.");`抛出了一个错误显示未满18岁

## 练习答案

+ ```java
  import java.util.Scanner;
  public class Day3_1 {
      public static void main(String[] args) {
          Scanner kevin=new Scanner(System.in);
          String email=kevin.nextLine();
          boolean is_right=false;
          for(char i : email.toCharArray()){
              if(i=='@'){
                  is_right=true;
              }
          }
          //try{
              if(!is_right){
                  throw new ArithmeticException("非法邮箱");
              }else{
                  System.out.println("这是一个合法邮箱");
              }
        //  }
        //  catch(ArithmeticException e){
              System.out.println("这是一个非法邮箱");
        //  }
  
          
      }
  }
  
  ```

+ 
