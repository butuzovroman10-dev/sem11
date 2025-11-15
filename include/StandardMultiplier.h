#pragma once
#include <Eigen/Dense>
#include <vector>
#include <chrono>

class StandardMultiplier {
public:
    static Eigen::MatrixXd multiply(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B);
    static double measureTime(const Eigen::MatrixXd& A, const Eigen::MatrixXd& B);
    static void analyzeComplexity();
    static void benchmark(int max_size = 256);
};