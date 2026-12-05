import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;
import model.Bond;
import model.CashFlow;
import service.BondPricingService;
import service.CashFlowScheduler;

public class Main {

    public static void main(String[] args) {

        Bond bond = new Bond(
            "YUBI001",
            new BigDecimal("10000.00"),
            new BigDecimal("0.08"),
            LocalDate.of(2026, 1, 1),
            LocalDate.of(2031, 1, 1),
            2
        );

        // Generate cash flows
        CashFlowScheduler scheduler = new CashFlowScheduler();

        List<CashFlow> cashFlows =
                scheduler.generateCashFlows(bond);

        System.out.println("BOND CASH FLOW SCHEDULE");
        System.out.println("-----------------------");

        for (CashFlow flow : cashFlows) {
            System.out.println(
                    flow.paymentDate()
                    + " | Coupon: " + flow.couponAmount()
                    + " | Principal: " + flow.principalAmount()
            );
        }

        // Calculate bond price
        BondPricingService pricingService =
                new BondPricingService();

        BigDecimal marketYield = new BigDecimal("0.09");

        BigDecimal price = pricingService.calculateBondPrice(
                cashFlows,
                marketYield,
                bond.getPaymentsPerYear()
        );

        System.out.println("-----------------------");
        System.out.println("Bond Price: Rs. " + price);
    }
}