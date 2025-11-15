#pragma once
#include <Eigen/Dense>
#include <vector>
#include <tuple>

class StrassenMultiplier {
public:
    static Eigen::MatrixXd multiply(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B);
    static double measureTime(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B);
    static void analyzeComplexity();
    
    // Для отладки и вывода промежуточных матриц
    static void setDebugMode(bool debug);
    static void printIntermediateMatrices();

private:
    static Eigen::MatrixXd strassenRecursive(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B);
    static bool debugMode;
    static std::vector<std::tuple<std::string, Eigen::MatrixXd>> intermediateMatrices;
};