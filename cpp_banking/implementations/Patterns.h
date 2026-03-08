#ifndef PATTERNS_H
#define PATTERNS_H

#include <memory>

template <typename T>
class Singleton {
protected:
    Singleton() = default;
    ~Singleton() = default;

public:
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;

    static std::shared_ptr<T> get_instance() {
        static std::shared_ptr<T> instance = std::make_shared<T>();
        return instance;
    }
};

#endif // PATTERNS_H