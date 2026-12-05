package model;

import java.math.BigDecimal;
import java.time.LocalDate;

public record CashFlow(
        LocalDate paymentDate,
        BigDecimal couponAmount,
        BigDecimal principalAmount) {

    public BigDecimal getTotalAmount() {
        return couponAmount.add(principalAmount);
    }
}