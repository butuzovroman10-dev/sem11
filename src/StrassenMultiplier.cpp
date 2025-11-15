#include "StrassenMultiplier.h"
#include "StandardMultiplier.h"  // Добавляем этот include
#include "MatrixUtils.h"
#include <iostream>
#include <chrono>

bool StrassenMultiplier::debugMode = false;
std::vector<std::tuple<std::string, Eigen::MatrixXd>> StrassenMultiplier::intermediateMatrices;

void StrassenMultiplier::setDebugMode(bool debug) {
    debugMode = debug;
    if (debug) {
        intermediateMatrices.clear();
    }
}

Eigen::MatrixXd StrassenMultiplier::multiply(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B) {
    if (debugMode) {
        intermediateMatrices.clear();
    }
    
    // Проверяем, что матрицы квадратные и размер является степенью двойки
    if (A.rows() != A.cols() || B.rows() != B.cols() || A.rows() != B.rows()) {
        throw std::invalid_argument("Matrices must be square and of same size for Strassen algorithm");
    }
    
    int n = A.rows();
    if ((n & (n - 1)) != 0) {
        throw std::invalid_argument("Matrix size must be power of 2 for Strassen algorithm");
    }
    
    return strassenRecursive(A, B);
}

Eigen::MatrixXd StrassenMultiplier::strassenRecursive(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B) {
    int n = A.rows();
    
    // Базовый случай для небольших матриц - используем стандартное умножение
    if (n <= 64) {
        return StandardMultiplier::multiply(A, B);
    }
    
    int newSize = n / 2;
    
    // Разбиение матриц на блоки
    Eigen::MatrixXd A11 = A.block(0, 0, newSize, newSize);
    Eigen::MatrixXd A12 = A.block(0, newSize, newSize, newSize);
    Eigen::MatrixXd A21 = A.block(newSize, 0, newSize, newSize);
    Eigen::MatrixXd A22 = A.block(newSize, newSize, newSize, newSize);
    
    Eigen::MatrixXd B11 = B.block(0, 0, newSize, newSize);
    Eigen::MatrixXd B12 = B.block(0, newSize, newSize, newSize);
    Eigen::MatrixXd B21 = B.block(newSize, 0, newSize, newSize);
    Eigen::MatrixXd B22 = B.block(newSize, newSize, newSize, newSize);
    
    // Вычисление промежуточных матриц M1-M7
    Eigen::MatrixXd M1 = strassenRecursive(A11 + A22, B11 + B22);
    Eigen::MatrixXd M2 = strassenRecursive(A21 + A22, B11);
    Eigen::MatrixXd M3 = strassenRecursive(A11, B12 - B22);
    Eigen::MatrixXd M4 = strassenRecursive(A22, B21 - B11);
    Eigen::MatrixXd M5 = strassenRecursive(A11 + A12, B22);
    Eigen::MatrixXd M6 = strassenRecursive(A21 - A11, B11 + B12);
    Eigen::MatrixXd M7 = strassenRecursive(A12 - A22, B21 + B22);
    
    if (debugMode) {
        intermediateMatrices.emplace_back("M1 = (A11 + A22) * (B11 + B22)", M1);
        intermediateMatrices.emplace_back("M2 = (A21 + A22) * B11", M2);
        intermediateMatrices.emplace_back("M3 = A11 * (B12 - B22)", M3);
        intermediateMatrices.emplace_back("M4 = A22 * (B21 - B11)", M4);
        intermediateMatrices.emplace_back("M5 = (A11 + A12) * B22", M5);
        intermediateMatrices.emplace_back("M6 = (A21 - A11) * (B11 + B12)", M6);
        intermediateMatrices.emplace_back("M7 = (A12 - A22) * (B21 + B22)", M7);
    }
    
    // Вычисление результирующих блоков
    Eigen::MatrixXd C11 = M1 + M4 - M5 + M7;
    Eigen::MatrixXd C12 = M3 + M5;
    Eigen::MatrixXd C21 = M2 + M4;
    Eigen::MatrixXd C22 = M1 - M2 + M3 + M6;
    
    if (debugMode) {
        intermediateMatrices.emplace_back("C11 = M1 + M4 - M5 + M7", C11);
        intermediateMatrices.emplace_back("C12 = M3 + M5", C12);
        intermediateMatrices.emplace_back("C21 = M2 + M4", C21);
        intermediateMatrices.emplace_back("C22 = M1 - M2 + M3 + M6", C22);
    }
    
    // Сборка результирующей матрицы
    Eigen::MatrixXd C(n, n);
    C.block(0, 0, newSize, newSize) = C11;
    C.block(0, newSize, newSize, newSize) = C12;
    C.block(newSize, 0, newSize, newSize) = C21;
    C.block(newSize, newSize, newSize, newSize) = C22;
    
    return C;
}

void StrassenMultiplier::printIntermediateMatrices() {
    if (!debugMode) {
        std::cout << "Debug mode is disabled. Enable it to see intermediate matrices." << std::endl;
        return;
    }
    
    std::cout << "\n=== Промежуточные матрицы Штрассена ===" << std::endl;
    for (const auto& [name, matrix] : intermediateMatrices) {
        std::cout << name << ":" << std::endl;
        MatrixUtils::printMatrix(matrix);
        std::cout << std::endl;
    }
}

double StrassenMultiplier::measureTime(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B) {
    auto start = std::chrono::high_resolution_clock::now();
    multiply(A, B);
    auto end = std::chrono::high_resolution_clock::now();
    return std::chrono::duration<double>(end - start).count();
}

void StrassenMultiplier::analyzeComplexity() {
    std::cout << "\n=== Анализ вычислительной сложности алгоритма Штрассена ===" << std::endl;
    std::cout << "Вычислительная сложность: O(n^log2(7)) ≈ O(n^2.807)" << std::endl;
    std::cout << "Рекуррентное соотношение: T(n) = 7T(n/2) + O(n²)" << std::endl;
    std::cout << "Количество операций: O(n^2.807)" << std::endl;
    std::cout << "Память: O(n²) + O(log n) для стека вызовов" << std::endl;
    std::cout << "Преимущество: Меньше асимптотическая сложность для больших n" << std::endl;
    std::cout << "Недостатки: Большая константа, overhead от рекурсии" << std::endl;
    std::cout << "Порог перехода к стандартному умножению: 64x64" << std::endl;
}