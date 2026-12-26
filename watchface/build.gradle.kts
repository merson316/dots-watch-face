plugins {
    alias(libs.plugins.android.application)
}

android {
    enableKotlin = false
    namespace = "io.github.merson316.dots"
    compileSdk = 34

    defaultConfig {
        applicationId = "io.github.merson316.dots"
        // Watch Face Format 5 needs Wear OS 7 (API 37).
        minSdk = 37
        targetSdk = 37
        versionCode = 1
        versionName = "0.1.0"
    }

    // Throwaway key for personal testing only. Never publish with it.
    signingConfigs {
        create("dotsTest") {
            storeFile = rootProject.file("dots-test.keystore")
            storePassword = "dotstest"
            keyAlias = "dots"
            keyPassword = "dotstest"
        }
    }

    buildTypes {
        debug {
            isMinifyEnabled = true
            signingConfig = signingConfigs.getByName("dotsTest")
        }
        release {
            isMinifyEnabled = true
            // Resources are only referenced from the watch face XML, so they must not be shrunk.
            isShrinkResources = false
            // Left unsigned on purpose: sign with a private key kept outside the repo.
        }
    }
}
