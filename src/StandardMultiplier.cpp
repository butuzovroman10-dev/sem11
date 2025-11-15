#include "StandardMultiplier.h"
#include "MatrixUtils.h"
#include <iostream>
#include <chrono>

Eigen::MatrixXd StandardMultiplier::multiply(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B) {
    int n = A.rows();
    int m = A.cols();
    int p = B.cols();
    
    if (m != B.rows()) {
        throw std::invalid_argument("Matrix dimensions don't match for multiplication");
    }
    
    Eigen::MatrixXd C(n, p);
    
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < p; j++) {
            C(i, j) = 0;
            for (int k = 0; k < m; k++) {
                C(i, j) += A(i, k) * B(k, j);
            }
        }
    }
    
    return C;
}

double StandardMultiplier::measureTime(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B) {
    auto start = std::chrono::high_resolution_clock::now();
    multiply(A, B);
    auto end = std::chrono::high_resolution_clock::now();
    return std::chrono::duration<double>(end - start).count();
}

void StandardMultiplier::analyzeComplexity() {
    std::cout << "\n=== Анализ вычислительной сложности стандартного алгоритма ===" << std::endl;
    std::cout << "Вычислительная сложность: O(n³)" << std::endl;
    std::cout << "Количество операций умножения: n × m × p" << std::endl;
    std::cout << "Количество операций сложения: n × m × p" << std::endl;
    std::cout << "Общее количество операций: 2 × n³ (для квадратных матриц)" << std::endl;
    std::cout << "Асимптотическая сложность: Θ(n³)" << std::endl;
    std::cout << "Память: O(n²)" << std::endl;
}

void StandardMultiplier::benchmark(int max_size) {
    std::cout << "\n=== Бенчмарк стандартного алгоритма ===" << std::endl;
    std::cout << "Размер матрицы\tВремя (сек)" << std::endl;
    
    for (int size = 16; size <= max_size; size *= 2) {
        auto A = MatrixUtils::generateRandomMatrix(size, size);
        auto B = MatrixUtils::generateRandomMatrix(size, size);
        
        double time = measureTime(A, B);
        std::cout << size << "x" << size << "\t\t" << time << std::endl;
    }
}