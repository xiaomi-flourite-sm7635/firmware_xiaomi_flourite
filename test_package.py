import unittest
from package import INCREMENTALS, validate_metadata


class MetadataTest(unittest.TestCase):
    def fixture(self, version='OS3.0.308.0.WPRMIXM'):
        return {'post-build-incremental': INCREMENTALS[version],
                'pre-device': 'flourite', 'ota-type': 'AB', 'post-sdk-level': '36'}

    def test_exact_known_full_otas(self):
        for release in INCREMENTALS:
            validate_metadata(self.fixture(release), release)

    def test_wrong_device_version_sdk_or_ota_type_rejected(self):
        release = 'OS3.0.308.0.WPRMIXM'
        for key, value in [('pre-device', 'rodin'), ('post-build-incremental', 'unknown'),
                           ('post-sdk-level', '37'), ('ota-type', 'BLOCK'),
                           ('pre-build-incremental', 'source-version')]:
            with self.subTest(key=key):
                metadata = self.fixture()
                metadata[key] = value
                with self.assertRaises(ValueError):
                    validate_metadata(metadata, release)


if __name__ == '__main__':
    unittest.main()
