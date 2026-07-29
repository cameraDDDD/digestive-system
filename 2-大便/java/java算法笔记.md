---
tags: [java]
date: 2026-07-29
source: ""
status: 大便
---

# 算法笔记

> great algorithms are the poetry of computation

### 栈

栈的链表实现

```java
public class Stack<Item> implements Iterable<Item>{
    private Node first;//链表头作为栈顶
    private int N;//元素数量

    //定义了节点类,这是一个嵌套类
    private class Node{
        Item item;
        Node next;
    }
    
    public boolean isEmpty(){return first == null;}//或N==0
    public int size(){return N;}

    public void push(Item item){
        Node oldfirst=first;
        first=new Node();
        first.item=item;
        first.next=oldfirst;
        N++;
    }

    public Item pop(){
        Item item=first.item;
        first = first.next;
        N--;
        return item;
    }

    //返回迭代器方法
    public Iterator<Item> iterator()
    {return new ListIterator();}
    private class ListIterator implements Iterator<Item>{
        private Node current=first;
        public boolean hasNext()
        {return current != null;}
        public Item next() {
            Item item = current.item;
            current = current.next;
            return item;
        }
        public void remove(){}//无需实现
    }

}

```

