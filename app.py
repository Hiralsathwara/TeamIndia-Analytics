import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Team India Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)
# Main Header
st.title("Team India | Performance Analytics")
st.caption(
    "Explore Indian cricket player statistics, "
    "performance trends and key insights."
)
st.divider()

players = [
   {"Name":"Virat Kohli","Role":"Batsman","Matches":280,"Runs":14000,"Wickets":5,"Image":"data:image/jpeg;base64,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"},
   {"Name":"Rohit Sharma","Role":"Batsman","Matches":250,"Runs":12000,"Wickets":8,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRTBLYb_4lCKeQUaNKAJwj2FZt6yheOCRGueQ6w3epV9A&s"},
   {"Name":"Jasprit Bumrah","Role":"Bowler","Matches":100,"Runs":300,"Wickets":250,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRu27OwwVLVxuMiVML6rLPkR5whZhzAC4OrQ_0gcgLoEQ&s"},
   {"Name":"Hardik Pandya","Role":"All-Rounder","Matches":120,"Runs":2800,"Wickets":90,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQNdZpe_Y2jvv8cM5Y_IB-ShCCc16UpAv9MzZjgqxmBrw&s=10"},
   {"Name":"Ravindra Jadeja","Role":"All-Rounder","Matches":180,"Runs":4000,"Wickets":220,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR-twLAzPom6s-0C_4CQ-RMw3DtartzbWxSo1YvXvcqlw&s=10"},
   {"Name":"Shubman Gill","Role":"Batsman","Matches":50,"Runs":2300,"Wickets":0,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQqIc9yxDLwew8gcjAxFLroM1uR5dg0UBuXwflka9f6Fw&s=10"},
   {"Name":"Mohammed Shami","Role":"Bowler","Matches":150,"Runs":500,"Wickets":300,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR2r-94Prl5O1Jk4XAKRaYkeLNyI0BvGoezGlQ6PrYiYQ&s=10"},
   {"Name":"KL Rahul","Role":"Batsman","Matches":140,"Runs":6000,"Wickets":0,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRWm4y65gCgEV5ayjLV6pxxXjJIlgCSxYKnCOzB6P2Icg&s=10"},
   {"Name":"Harshit Rana","Role":"Bowler","Matches":100,"Runs":2500,"Wickets":56,"Image":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRHmTFKdTOidxcAls6qWT932nmmBmGu1cqyVmhmhNSRsw&s=10"},
]
# step 1 CONVERT ROW DATA INTO DATAFRAME
df=pd.DataFrame(players)
with st.sidebar:
    menu = option_menu(
        menu_title="Cricket Analytics",
        options=["Overview", "Visuals", "Analysis"],
        icons=["speedometer2", "bar-chart-line", "people"],
        menu_icon="trophy",
        default_index=0
    )
    st.divider()

    if menu in ["Overview", "Visuals"]:
        st.header("Filter Options")

        role_filter = st.multiselect(
            "Select Player Role",
            options=df["Role"].unique(),
            default=df["Role"].unique()
        )
        min_matches = st.slider(
            "Minimum Matches Played",
            min_value=0,
            max_value=300,
            value=50
        )
        filter_df = df[
            (df["Role"].isin(role_filter)) &
            (df["Matches"] >= min_matches)
            ]
        st.caption(
            f"Showing {len(filter_df)} of {len(df)} players"
        )


if menu == "Overview":
    if filter_df.empty:
        st.warning("No players match the selected filters.")
        st.stop()

    st.header("Team Overview")
    st.caption("Key performance indicators and player statistics.")
    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "Total Players",
        len(filter_df),
        border=True
    )
    col2.metric(
        "Player Appearances",
        f"{filter_df['Matches'].sum():,}",
        border=True
    )
    col3.metric(
        "Total Runs",
        f"{filter_df['Runs'].sum():,}",
        border=True
    )
    col4.metric(
        "Total Wickets",
        f"{filter_df['Wickets'].sum():,}",
        border=True
    )
    st.divider()

    # Player Statistics
    st.subheader("Player Performance Overview")
    st.dataframe(
        filter_df.drop(columns=["Image"], errors="ignore"),
        hide_index=True,
        use_container_width=True
    )
    st.divider()

    col1, col2 = st.columns(2)
    # Top Run Scorers
    with col1:
        with st.container(border=True):
            st.subheader(" Top 3 Run Scorers")
            st.caption("Players with the highest total runs.")
            top_batsman = filter_df.nlargest(3, "Runs")
            fig = px.bar(
                top_batsman,
                x="Runs",
                y="Name",
                orientation="h",
                text="Runs",
                color_discrete_sequence=["#3B82F6"]
            )
            fig.update_layout(
                yaxis=dict(autorange="reversed"),
                xaxis_title="Total Runs",
                yaxis_title=None,
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)
    # Top Wicket Takers
    with col2:
        with st.container(border=True):
            st.subheader(" Top 3 Wicket Takers")
            st.caption("Players with the highest total wickets.")
            top_bowlers = filter_df.nlargest(3, "Wickets")
            fig = px.bar(
                top_bowlers,
                x="Wickets",
                y="Name",
                orientation="h",
                text="Wickets",
                color_discrete_sequence=["#14B8A6"]
            )
            fig.update_layout(
                yaxis=dict(autorange="reversed"),
                xaxis_title="Total Wickets",
                yaxis_title=None,
                height=300
            )
            st.plotly_chart(fig, use_container_width=True)

#    ---------------------visuals insights
elif menu == "Visuals":
    if filter_df.empty:
        st.warning("No players match the selected filters.")
        st.stop()

    st.header(" Performance Insights")
    st.caption(
        "Explore batting, bowling and player experience "
        "through interactive visualizations."
    )
    role_colors = {
        "Batsman": "#3B82F6",
        "Bowler": "#F59E0B",
        "All-Rounder": "#14B8A6"
    }
    col1, col2 = st.columns(2)
    # Scatter Chart
    with col1:
        with st.container(border=True):
            st.subheader("Runs vs. Matches Played")
            st.caption(
                "Relationship between experience and batting performance."
            )
            fig_runs = px.scatter(
                filter_df,
                x="Matches",
                y="Runs",
                color="Role",
                size="Runs",
                hover_name="Name",
                color_discrete_map=role_colors
            )
            fig_runs.update_layout(height=350)
            st.plotly_chart(fig_runs,use_container_width=True)
    # Donut Chart
    with col2:
        with st.container(border=True):
            st.subheader("Wicket Distribution")
            st.caption("Individual contribution to total wickets.")
            if filter_df["Wickets"].sum() == 0:
                st.info("No wickets recorded for the selected players.")
            else:
                fig_wickets = px.pie(
                    filter_df[filter_df["Wickets"] > 0],
                    names="Name",
                    values="Wickets",
                    hole=0.5
                )
                fig_wickets.update_layout(height=350)
                st.plotly_chart(fig_wickets,use_container_width=True)
    # Bar Chart
    with st.container(border=True):
        st.subheader("Player Experience")
        st.caption("Comparison of total matches played by each player.")
        fig_exp = px.bar(
            filter_df.sort_values("Matches", ascending=False),
            x="Name",
            y="Matches",
            color="Role",
            text="Matches",
            color_discrete_map=role_colors
        )
        fig_exp.update_layout(
            xaxis_title="Player Name",
            yaxis_title="Matches Played",
            height=400
        )
        st.plotly_chart(fig_exp,use_container_width=True)


elif menu == "Analysis":
    st.header(" Advanced Player Analysis")
    st.caption("Compare individual performance and explore player profiles.")
    tab1, tab2 = st.tabs([
        "Player Comparison",
        "Player Search"
    ])
    # Player Comparison
    with tab1:
        col1, col2 = st.columns(2)
        player1_name = col1.selectbox(
            "Select First Player",
            df["Name"].unique(),
            index=0
        )
        player2_name = col2.selectbox(
            "Select Second Player",
            df["Name"].unique(),
            index=1
        )
        if player1_name != player2_name:
            p1_data = df[df["Name"] == player1_name].iloc[0]
            p2_data = df[df["Name"] == player2_name].iloc[0]
            st.divider()

            col1, col2 = st.columns(2)
            with col1:
                with st.container(border=True):
                    st.subheader(player1_name)
                    st.caption(p1_data["Role"])
                    st.metric("Matches", p1_data["Matches"])
                    st.metric("Runs", f"{p1_data['Runs']:,}")
                    st.metric("Wickets", p1_data["Wickets"])
            with col2:
                with st.container(border=True):
                    st.subheader(player2_name)
                    st.caption(p2_data["Role"])
                    st.metric("Matches", p2_data["Matches"])
                    st.metric("Runs", f"{p2_data['Runs']:,}")
                    st.metric("Wickets", p2_data["Wickets"])
            compare_df = pd.DataFrame({
                "Metric": ["Matches", "Runs", "Wickets"],
                player1_name: [
                    p1_data["Matches"],
                    p1_data["Runs"],
                    p1_data["Wickets"]
                ],
                player2_name: [
                    p2_data["Matches"],
                    p2_data["Runs"],
                    p2_data["Wickets"]
                ]
            })
            st.subheader("Statistical Comparison")
            st.dataframe(
                compare_df,
                hide_index=True,
                use_container_width=True
            )
            compare_df_melted = compare_df.melt(
                id_vars="Metric",
                var_name="Player",
                value_name="Value"
            )
            # st.caption("Melted Dataframe")
            # st.dataframe(compare_df_melted)

            # Separate charts for different metric scales
            columns = st.columns(3)
            for col, metrics in zip(
                    columns, ["Matches", "Runs", "Wickets"]  #pairing the left column with "Matches", the middle with "Runs", and the right with "Wickets"
            ):
                with col:
                    with st.container(border=True):
                        st.subheader(metrics)

                        metric_df = compare_df_melted[
                            compare_df_melted["Metric"] == metrics
                            ]

                        fig_compare = px.bar(
                            metric_df,
                            x="Player",
                            y="Value",
                            color="Player",
                            text="Value",
                            color_discrete_sequence=[
                                "#3B82F6", "#14B8A6"
                            ]
                        )
                        fig_compare.update_layout(
                            showlegend=False,
                            xaxis_title=None,
                            yaxis_title=metrics,
                            height=300
                        )
                        st.plotly_chart(
                            fig_compare,
                            use_container_width=True
                        )
        else:
            st.warning("Please select two different players.")
    # Player Search
    with tab2:
        st.subheader("Search Player Profile")
        search_query = st.text_input(
            "Player Name",
            placeholder="Search for Virat Kohli, Rohit Sharma..."
        ).strip()

        if search_query:
            search_df = df[
                df["Name"].str.contains(
                    search_query,
                    case=False,  #  Ignores capital letters,
                    regex=False  #Reads every symbol as plain text not  Reads special symbols as search rules
                )
            ]
            if not search_df.empty:
                st.success(f"{len(search_df)} player(s) found.")

                # reads that table one player row at a time, skips the row number, and hands you that player's stats.
                #.iterrows() — Goes down the table row by row. Each time, it hands out two things: the row number and the row's data.
                for _, player in search_df.iterrows():
                    with st.container(border=True):
                        col1, col2 = st.columns([1, 3])
                        with col1:
                            player_image = player.get("Image")
                            # checks that a player's image link is neither missing (NaN/None) nor an empty string ("") before trying to display it.
                            if pd.notna(player_image) and player_image:
                                st.image(
                                    player_image,
                                    width=150
                                )
                            else:
                                st.info("Photo not available")
                        with col2:
                            st.subheader(player["Name"])
                            st.caption(player["Role"])
                            m1, m2, m3 = st.columns(3)
                            m1.metric("Matches", player["Matches"])
                            m2.metric("Runs", player["Runs"])
                            m3.metric("Wickets", player["Wickets"])
            else:
                st.warning("No player found with that name.")
        else:
            st.info("Enter a player name to explore their profile.")

st.divider()
st.caption("Team India Analytics ")
