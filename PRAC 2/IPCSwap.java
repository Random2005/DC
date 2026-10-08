class SharedData {
    int a = 10;
    int b = 20;
    boolean ready = false;
    synchronized void sendData() {
        System.out.println("Original Values");
        System.out.println("A = " + a);
        System.out.println("B = " + b);
        ready = true;
        notify();
    }
    synchronized void receiveData() {
        while (!ready) {
            try {
                wait();
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
        int temp = a;
        a = b;
        b = temp;
        System.out.println("\nAfter Swapping");
        System.out.println("A = " + a);
        System.out.println("B = " + b);
    }
}
class Sender extends Thread {
    SharedData obj;
    Sender(SharedData obj) {
        this.obj = obj;
    }
    public void run() {
        obj.sendData();
    }
}
class Receiver extends Thread {
    SharedData obj;
    Receiver(SharedData obj) {
        this.obj = obj;
    }
    public void run() {
        obj.receiveData();
    }
}
public class IPCSwap {
    public static void main(String args[]) {
        SharedData obj = new SharedData();
        Receiver r = new Receiver(obj);
        Sender s = new Sender(obj);
        r.start();
        s.start();
    }
}
