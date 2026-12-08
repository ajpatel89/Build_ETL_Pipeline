import pandas as pd

def transform_data(features_df, sales_df, stores_df):

    # Convert Date columns from 'str' to 'date'
    features_df['Date'] = pd.to_datetime(features_df['Date'])
    sales_df['Date']    = pd.to_datetime(sales_df['Date'], dayfirst = True)

    # Drop 'MarkDown' cols as NaN
    markdown_cols = ['MarkDown1','MarkDown2','MarkDown3','MarkDown4','MarkDown5']
    features_df   = features_df.drop(columns = markdown_cols, errors = 'ignore')

    # Drop Dupicates
    dim_store = stores_df.drop_duplicates().reset_index(drop = True)
    dim_date = sales_df[['Date', 'IsHoliday']].drop_duplicates().copy()

    dim_date['year']  = dim_date['Date'].dt.year
    dim_date['month'] = dim_date['Date'].dt.month
    dim_date['week'] = dim_date['Date'].dt.isocalendar().week.astype(int)

    dim_feature = features_df.drop_duplicates().reset_index(drop = True)

    fact_sales = sales_df.copy()

    # Change to lowercase with '_' separator
    def normalise(df): 
        df.columns = df.columns.str.lower().str.replace(' ','_')
        return df

    dim_date = normalise(dim_date)
    dim_feature = normalise(dim_feature)
    dim_store = normalise(dim_store)
    fact_sales = normalise(fact_sales)

    return fact_sales, dim_store, dim_date, dim_feature