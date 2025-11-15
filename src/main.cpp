#include "StandardMultiplier.h"
#include "StrassenMultiplier.h"
#include "MatrixUtils.h"
#include <iostream>
#include <iomanip>
#include <cmath>

void demonstrateSmallMatrices() {
    std::cout << "=== Демонстрация на маленьких матрицах 4x4 ===" << std::endl;
    
    // Создаем маленькие матрицы для демонстрации (степень двойки)
    Eigen::MatrixXd A = MatrixUtils::generateSequentialMatrix(4, 4);
    Eigen::MatrixXd B = MatrixUtils::generateSequentialMatrix(4, 4);
    
    std::cout << "Матрица A:" << std::endl;
    MatrixUtils::printMatrix(A);
    std::cout << "\nМатрица B:" << std::endl;
    MatrixUtils::printMatrix(B);
    
    // Стандартное умножение
    auto C_standard = StandardMultiplier::multiply(A, B);
    std::cout << "\nРезультат стандартного умножения:" << std::endl;
    MatrixUtils::printMatrix(C_standard);
    
    // Умножение Штрассена с выводом промежуточных матриц
    StrassenMultiplier::setDebugMode(true);
    auto C_strassen = StrassenMultiplier::multiply(A, B);
    std::cout << "\nРезультат умножения Штрассена:" << std::endl;
    MatrixUtils::printMatrix(C_strassen);
    
    // Вывод промежуточных матриц
    StrassenMultiplier::printIntermediateMatrices();
    
    // Проверка корректности
    bool correct = MatrixUtils::areMatricesEqual(C_standard, C_strassen);
    std::cout << "\nРезультаты совпадают: " << (correct ? "ДА" : "НЕТ") << std::endl;
}

void demonstrateMediumMatrices() {
    std::cout << "\n\n=== Демонстрация на матрицах 8x8 ===" << std::endl;
    
    // Матрицы 8x8 (степень двойки)
    Eigen::MatrixXd A = MatrixUtils::generateRandomMatrix(8, 8, 1);
    Eigen::MatrixXd B = MatrixUtils::generateRandomMatrix(8, 8, 2);
    
    std::cout << "Матрица A (первые 4x4 элементов):" << std::endl;
    MatrixUtils::printMatrix(A);
    std::cout << "\nМатрица B (первые 4x4 элементов):" << std::endl;
    MatrixUtils::printMatrix(B);
    
    // Сравнение времени
    double time_standard = StandardMultiplier::measureTime(A, B);
    double time_strassen = StrassenMultiplier::measureTime(A, B);
    
    std::cout << "\nВремя выполнения:" << std::endl;
    std::cout << "  Стандартный: " << std::fixed << std::setprecision(6) << time_standard << " сек" << std::endl;
    std::cout << "  Штрассен:    " << time_strassen << " сек" << std::endl;
    std::cout << "  Отношение:   " << time_standard / time_strassen << std::endl;
}

void performanceComparison() {
    std::cout << "\n\n=== Сравнение производительности на больших матрицах ===" << std::endl;
    std::cout << "Размер\tСтандартный(сек)\tШтрассен(сек)\tОтношение" << std::endl;
    
    // Тестируем на степенях двойки
    for (int size = 64; size <= 512; size *= 2) {
        auto A = MatrixUtils::generateRandomMatrix(size, size, size);
        auto B = MatrixUtils::generateRandomMatrix(size, size, size + 1);
        
        double time_standard = StandardMultiplier::measureTime(A, B);
        double time_strassen = StrassenMultiplier::measureTime(A, B);
        
        std::cout << size << "x" << size << "\t" 
                  << std::fixed << std::setprecision(4) << time_standard << "\t\t"
                  << time_strassen << "\t\t"
                  << time_standard / time_strassen << std::endl;
    }
}

void complexityAnalysis() {
    std::cout << "\n\n=== Теоретический анализ сложности ===" << std::endl;
    
    // Теоретическое сравнение количества операций
    std::cout << "Сравнение количества операций умножения:" << std::endl;
    std::cout << "Размер\tСтандартный(n³)\tШтрассен(n^2.807)\tОтношение" << std::endl;
    
    for (int n = 2; n <= 1024; n *= 2) {
        double standard_ops = pow(n, 3);
        double strassen_ops = pow(n, log2(7));
        std::cout << n << "\t" << (long long)standard_ops << "\t\t" 
                  << (long long)strassen_ops << "\t\t"
                  << standard_ops / strassen_ops << std::endl;
    }
}

int main() {
    std::cout << "=== Сравнение алгоритмов умножения матриц ===" << std::endl;
    std::cout << "Стандартный алгоритм vs Алгоритм Штрассена" << std::endl;
    
    // Анализ сложности
    StandardMultiplier::analyzeComplexity();
    StrassenMultiplier::analyzeComplexity();
    
    // Демонстрация на маленьких матрицах
    demonstrateSmallMatrices();
    
    // Демонстрация на средних матрицах
    demonstrateMediumMatrices();
    
    // Сравнение производительности
    performanceComparison();
    
    // Теоретический анализ
    complexityAnalysis();
    
    // Бенчмарк
    std::cout << "\n\n=== Бенчмарк стандартного алгоритма ===" << std::endl;
    StandardMultiplier::benchmark(256);
    
    return 0;
}