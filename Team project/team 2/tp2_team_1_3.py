
import matplotlib

# Use TkAgg backend for matplotlib to avoid issues with certain environments
try:
    matplotlib.use('TkAgg')
except Exception:
    pass

import matplotlib.pyplot as plt
import pandas as pd


# Feature columns extracted in Task 2 (excludes Path and ClassId)
FEATURE_COLUMNS = [
    'hue_mean',
    'hue_std',
    'saturation_mean',
    'saturation_std',
    'value_mean',
    'value_std',
    'number_lines',
    'has_circle',
    'has_triangle',
]

OUTPUT_FILE = 'KNN_feature_space.png'


def scale_features(df, feature_columns):
    """Standardize the given columns of df in place: (x - mean) / std."""
    for col in feature_columns:
        mean = df[col].mean()
        std = df[col].std()

        if std == 0:
            # Constant column: every value equals the mean
            df[col] = 0.0
        else:
            df[col] = (df[col] - mean) / std


def plot_features(df, xfeature, yfeature, zfeature):
    """Create a 2D or 3D scatter plot colored by ClassId and save it."""

    deer = df[df['ClassId'] == 0]
    left = df[df['ClassId'] == 1]

    fig = plt.figure(figsize=(10, 8))

    # Create a 2D scatter plot if zfeature is empty
    if zfeature == '':
        ax = fig.add_subplot(111)

        ax.scatter(
            deer[xfeature],
            deer[yfeature],
            c='red',
            alpha=0.6,
            label='Deer Warning (ClassId 0)'
        )

        ax.scatter(
            left[xfeature],
            left[yfeature],
            c='blue',
            alpha=0.6,
            label='Left Turn Ahead (ClassId 1)'
        )

        ax.set_xlabel(xfeature)
        ax.set_ylabel(yfeature)
        ax.set_title(f'2D Feature Space: {xfeature} vs. {yfeature}')
        ax.grid(True)

    # Create a 3D scatter plot if zfeature is provided
    else:
        ax = fig.add_subplot(111, projection='3d')

        ax.scatter(
            deer[xfeature],
            deer[yfeature],
            deer[zfeature],
            c='red',
            alpha=0.6,
            label='Deer Warning (ClassId 0)'
        )

        ax.scatter(
            left[xfeature],
            left[yfeature],
            left[zfeature],
            c='blue',
            alpha=0.6,
            label='Left Turn Ahead (ClassId 1)'
        )

        ax.set_xlabel(xfeature)
        ax.set_ylabel(yfeature)
        ax.set_zlabel(zfeature)

        ax.set_title(
            f'3D Feature Space: {xfeature} vs. '
            f'{yfeature} vs. {zfeature}'
        )

    # Add legend and save the figure
    ax.legend()
    plt.savefig(OUTPUT_FILE)

    print(f'Scatter plot saved to {OUTPUT_FILE}')

    plt.show()


def main():
    # Collect user inputs
    csv_path = input(
        'Enter the name of CSV image features file:\n'
    ).strip()

    apply_scaling = input(
        'Do you want to apply feature scaling? (yes/no):\n'
    ).strip().lower()

    # Load the features
    df = pd.read_csv(csv_path)

    # Optionally scale features
    if apply_scaling in ('yes', 'y'):
        print('Applying feature scaling to the dataset...')

        cols = [
            c for c in FEATURE_COLUMNS
            if c in df.columns
        ]

        scale_features(df, cols)

        print('Feature scaling applied successfully.')

    else:
        print('Proceeding without feature scaling.')

    # Show dataset size and head
    print()
    print('Feature Dataset Shape:')
    print(df.shape)

    print()
    print('Feature Dataset Head:')
    print(df.head())

    print()

    # Choose features to plot
    xfeature = input(
        'Enter the column to use as the x-axis feature:\n'
    ).strip()

    print()

    yfeature = input(
        'Enter the column to use as the y-axis feature:\n'
    ).strip()

    print()

    zfeature = input(
        'Enter the column to use as the z-axis feature '
        '(or press Enter to skip):\n'
    ).strip()

    print()

    plot_features(df, xfeature, yfeature, zfeature)


# Execute the main function if the script is run directly
if __name__ == '__main__':
    main()
