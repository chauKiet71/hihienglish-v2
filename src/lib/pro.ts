export type ProDurationUnit = "day" | "month" | "year";

export type ProPlan = {
  id: string;
  name: string;
  durationValue: number;
  durationUnit: ProDurationUnit;
  price: number;
  discount: number;
};

export type ProSubscription = {
  planName: string;
  startsAt: string;
  endsAt: string;
};

export type ProPayment = {
  id: string;
  status: "pending" | "paid" | "failed" | "refunded";
  amount: number;
  transferCode: string;
  planName: string;
  durationValue: number;
  durationUnit: ProDurationUnit;
  bank: string;
  account: string;
  holder: string;
  qrUrl: string;
};

const durationLabels: Record<ProDurationUnit, string> = {
  day: "ngày",
  month: "tháng",
  year: "năm",
};

export function formatProDuration(plan: Pick<ProPlan, "durationValue" | "durationUnit">) {
  return `${plan.durationValue} ${durationLabels[plan.durationUnit]}`;
}

export function discountedPrice(plan: Pick<ProPlan, "price" | "discount">) {
  return Math.round(plan.price * (1 - plan.discount / 100));
}

export function formatVnd(value: number) {
  return `${new Intl.NumberFormat("vi-VN").format(value)} ₫`;
}
