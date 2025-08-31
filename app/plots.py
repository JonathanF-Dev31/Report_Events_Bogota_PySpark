import matplotlib.pyplot as plt

def create_graph_districts(events_x_district_pd):
    plt.figure(figsize=(10,6))
    plt.barh(events_x_district_pd["Localidad"], events_x_district_pd["count"], color="skyblue")
    plt.xlabel("Quantity of events")
    plt.ylabel("District")
    plt.title("Events by district in Bogotá")
    plt.xlim(0, events_x_district_pd["count"].max() + 20)

    for index, value in enumerate(events_x_district_pd["count"]):
        plt.text(value + 1, index, str(value), va='center')

    plt.tight_layout()
    plt.savefig("/workspace/results/events_by_district.png")


def create_graph_months(events_x_month_pd):
    plt.figure(figsize=(10,6))
    plt.barh(events_x_month_pd["Mes_nombre"], events_x_month_pd["count"], color="skyblue")
    plt.xlabel("Quantity of events")
    plt.ylabel("Month")
    plt.title("Events by month in Bogotá")
    plt.xlim(0, events_x_month_pd["count"].max() + 10)

    for index, value in enumerate(events_x_month_pd["count"]):
        plt.text(value + 1, index, str(value), va='center')

    plt.tight_layout()
    plt.savefig("/workspace/results/events_by_month.png")
