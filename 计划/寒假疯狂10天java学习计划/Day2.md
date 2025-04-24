# Day2



## 任务

+ [x] 学习接口(**interface**关键字)概念
+ [x] 学习接口的多继承语法

## 练习

+ [x] 用接口模拟有关音乐播放和暂停的行为
+ [ ] 自行实现更多的功能

## 总结

+ 接口是一个完全的抽象类,用`interface`关键字定义(无需class)

## 练习答案

+ ```java
  interface Player {
      void play();
      void close();
  }
  class Vidio implements Player {
      private boolean is_playing;
      Vidio(){
          this.is_playing = false;
      }
      public void play() {
          if (is_playing) {
              System.out.println("The vidio is already playing!");
          } else {
              is_playing = true;
              System.out.println("The vidio is open now!");
          }
      }
      public void close() {
          if (is_playing) {
              is_playing = false;
              System.out.println("The vidio is close now!");
          } else {
              System.out.println("The vidio is already close!");
          }
      }
  }
  public class Music{
      public static void main(String[] args) {
          Vidio kevin = new Vidio();
          kevin.play();
          kevin.close();
      }
  }
  ```

  

## 注意

+ 在 Java 8 之前，接口中的方法不能有实现体，必须是抽象方法。如果需要在接口中提供方法的实现（即默认实现），必须使用 `default` 关键字。例如，正确的写法应该是：

  ```java
  default void play() {
      System.out.println("The music is playing");
  }//接口中的方法
  ```