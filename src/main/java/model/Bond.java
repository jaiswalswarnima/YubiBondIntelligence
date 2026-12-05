
package model;

import java.math.BigDecimal;
import java.time.LocalDate;

public class Bond {

    private final String bondId;
    private final BigDecimal faceValue;
    private final BigDecimal couponRate;
    private final LocalDate issueDate;
    private final LocalDate maturityDate;
    private final int paymentsPerYear;

    public Bond(
            String bondId,
            BigDecimal faceValue,
            BigDecimal couponRate,
            LocalDate issueDate,
            LocalDate maturityDate,
            int paymentsPerYear) {

        if (bondId == null || bondId.isBlank()) {
            throw new IllegalArgumentException("Bond ID is required");
        }

        if (faceValue == null ||
                faceValue.compareTo(BigDecimal.ZERO) <= 0) {
            throw new IllegalArgumentException("Invalid face value");
        }

        if (couponRate == null ||
                couponRate.compareTo(BigDecimal.ZERO) < 0 ||
                couponRate.compareTo(BigDecimal.ONE) > 0) {
            throw new IllegalArgumentException(
                    "Coupon rate must be between 0 and 1");
        }

        if (issueDate == null || maturityDate == null ||
                !maturityDate.isAfter(issueDate)) {
            throw new IllegalArgumentException("Invalid bond dates");
        }

        if (paymentsPerYear != 1 && paymentsPerYear != 2
                && paymentsPerYear != 4 && paymentsPerYear != 12) {
            throw new IllegalArgumentException("Invalid payment frequency");
        }

        this.bondId = bondId.trim();
        this.faceValue = faceValue;
        this.couponRate = couponRate;
        this.issueDate = issueDate;
        this.maturityDate = maturityDate;
        this.paymentsPerYear = paymentsPerYear;
    }

    public String getBondId() {
        return bondId;
    }

    public BigDecimal getFaceValue() {
        return faceValue;
    }

    public BigDecimal getCouponRate() {
        return couponRate;
    }

    public LocalDate getIssueDate() {
        return issueDate;
    }

    public LocalDate getMaturityDate() {
        return maturityDate;
    }

    public int getPaymentsPerYear() {
        return paymentsPerYear;
    }
}
