export abstract class Singleton<T> {
    private static instance: T;

    protected constructor() {}

    public static getInstance<U extends Singleton<U>>(this: new () => U): U {
        if (!Singleton.instance) {
            Singleton.instance = new (this as any)();
        }
        return Singleton.instance as U;
    }
}